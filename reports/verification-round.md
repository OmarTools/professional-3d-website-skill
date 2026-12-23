# Verification round: negative QA test and real asset-tool run

Date: 2026-12-23. This round closes the two "not verified" gaps from `reports/v2.3-upgrade.md`: the QA harness had only passed a good page, and the asset toolchain commands had never been run. Tests used temporary files and tools outside the repository content and were removed afterwards.

## 1. Negative test of the QA harness

Goal: prove the checks fail when a page is broken. `tools/test_qa_negative.py` writes a deliberately bad page to `reports/_qa-negative-test/` (temporary). The page has no `lang`, no meta description, an `h2`-less jump from `h1` to `h3`, a duplicate id, no skip link, a console error, an uncaught error, a 404 image without `alt`, an icon button without a name, an unlabelled text input, grey-on-white text at 1.61:1, a blank canvas, a 1600 px wide element, and a 16×16 px button.

Command: serve the folder on 127.0.0.1 and run `_skill-web-3d-qa/scripts/qa_check.py`. Result saved in `reports/qa-negative-test.json`.

| Check | Expected | Observed |
|---|---|---|
| console | fail | fail: console error, 404, pageerror listed |
| requests | fail | fail: `missing-image.png` 404 |
| document | fail | fail: missing lang, meta description, heading jump, duplicate id, no skip link |
| labels | fail | fail: 1 unnamed control, 1 unlabelled field, 1 image without alt |
| contrast | fail | fail: ratio 1.61, need 4.5, `rgb(204,204,204)` on `rgb(255,255,255)` |
| canvas | fail | fail: `flat: true`, stddev 0/0/0, 1 distinct colour, box 300×150 |
| overflow_desktop | fail | fail: scrollW 1600 > clientW 1440 |
| overflow_mobile | fail | fail: scrollW 1600 > clientW 390 |
| reduced_motion | fail | fail: same console, 404, and page errors |
| tap_targets | warn | warn: 16×16 button and 177×21 text input |
| keyboard | pass | pass: 8 stops, outline or shadow present |
| vitals | pass | pass: CLS 0, lab LCP 164 ms, 2.8 KiB |
| no_javascript | pass | pass: `h1` text and 83 words in the HTML |

Summary: 3 pass, 9 fail, 1 warn; exit code 2. Every intended fault was caught by the intended check. The three passes are correct for this page (browser-default button outlines exist, load is fast, text is in the HTML).

Note: the page could not produce a layout shift in this setup (CLS 0), so the CLS fail path was not exercised by this test.

## 2. Real asset-tool run

Tools installed in a temporary folder with npm (removed afterwards): `@gltf-transform/cli` 4.5.1, `gltf-validator` 2.0.0-dev.3.10. Test files: three Khronos glTF sample assets, used for testing only (BoxTextured 5,956 bytes; AnimatedMorphCube 6,752 bytes; DamagedHelmet 3,773,916 bytes). Their licences were not reviewed for redistribution, so none of these files, nor any file derived from them, is in the repository.

### 2.1 What gltf-transform 4.5.1 did

| Command | Observed |
|---|---|
| `gltf-transform --version` | `4.5.1` |
| `inspect BoxTextured.glb` | works; prints scene, mesh, material, and texture tables |
| `optimize DamagedHelmet.glb out.glb --compress draco --texture-compress webp` | works: 3.77 MB → 1.34 MB |
| `webp DamagedHelmet.glb out.glb` | works: 3.77 MB → 1.82 MB |
| `resize DamagedHelmet.glb out.glb --width 1024 --height 1024` | works: 3.77 MB → 1.25 MB |
| `meshopt BoxTextured.glb out.glb` | works: 5.96 KB → 6.36 KB (larger: compression overhead on a tiny file) |
| `draco BoxTextured.glb out.glb` | works: 5.96 KB → 5.22 KB |
| `weld`, then `simplify --ratio 0.5 --error 0.001`, then `dedup`, then `prune` (each as its own command) | works: 3.77 MB → 3.68 MB; triangles 15,452 → 12,378 |
| `weld simplify dedup prune in.glb out.glb` (chained in one call) | **fails**: prints the `weld` synopsis. One command per step is required |
| `etc1s` and `uastc` | **fail on this machine**: `error: Command "ktx" not found. Please install KTX-Software 4.4.0+`. No output file written |

Corrections made to `_skill-v2.3/references/asset-pipeline.md` after these results: the one-command-per-step rule, the KTX-Software requirement for `etc1s`/`uastc`, and the measured examples above.

### 2.2 glTF-Validator 2.0.0-dev.3.10

| File | Errors | Warnings | Infos | Notes |
|---|---:|---:|---:|---|
| BoxTextured.glb | 0 | 0 | 0 | 12 triangles, 1 draw call |
| AnimatedMorphCube.glb | 0 | 0 | 1 | 10 hints (missing bufferView targets) |
| DamagedHelmet.glb | 0 | 1 | 0 | `MESH_PRIMITIVE_GENERATED_TANGENT_SPACE`; 15,452 triangles |
| helmet-optimize.glb (draco + webp) | 0 | 1 | 2 | `UNSUPPORTED_EXTENSION` for `KHR_draco_mesh_compression`; `UNUSED_OBJECT` |
| box-meshopt.glb | 0 | 0 | 1 | `UNSUPPORTED_EXTENSION` for `EXT_meshopt_compression` |
| box-draco.glb | 0 | 0 | 2 | `UNSUPPORTED_EXTENSION` for `KHR_draco_mesh_compression`; `UNUSED_OBJECT` |
| helmet-clean.glb (weld + simplify + dedup + prune) | 0 | 1 | 0 | generated-tangent warning; 12,378 triangles |

This confirms on real files that the validator passes compressed output while reporting the compression extensions as unvalidated, and that it finds real asset warnings the audit script does not.

### 2.3 `glb_audit.py` on real files

| File | Observed |
|---|---|
| AnimatedMorphCube.glb | 12 triangles, 24 vertices, 1 draw call, 1 animation of 4.2 s, pass, exit 0 |
| DamagedHelmet.glb | 15,452 triangles, 14,556 vertices, 1 draw call, 3.599 MiB → warn `file_size`, exit 0. Triangle count matches the validator |
| helmet-optimize.glb | 15,188 triangles, 14,235 vertices, compression `draco`, warn `required_extensions: [EXT_texture_webp, KHR_draco_mesh_compression]`, exit 0 |
| box-meshopt.glb | 12 triangles, compression `meshopt`, warn `required_extensions: [EXT_meshopt_compression, KHR_mesh_quantization]`, exit 0 |
| box-draco.glb | 12 triangles, compression `draco`, warn `required_extensions: [KHR_draco_mesh_compression]`, exit 0 |
| helmet-clean.glb | 12,378 triangles, 12,080 vertices, 3.506 MiB → warn `file_size`, exit 0. Triangle count matches the validator |

The script now has evidence on real files for: triangle and vertex counts (equal to validator totals on three files), animation duration, Draco and Meshopt detection, required-extension listing, and file-size warnings. It was not tested on a KTX2 texture file, an external-buffer `.gltf`, a skinned model, or a file above the fail limits (only the override test on a synthetic cube reached a fail).

## 3. Limits of this round

- Everything ran on this Windows machine with Python 3.14 and Node 24. KTX-Software was not installed, so `etc1s`/`uastc`/`ktx create` and the KTX2 path remain unexecuted.
- `splat-transform` was not installed or run.
- The QA negative test ran in headless Chromium with software WebGL only; the CLS fail path and the focus-indicator fail path were not triggered.
- Khronos sample assets were used as inputs only; their licences vary per model and nothing derived from them is committed.
