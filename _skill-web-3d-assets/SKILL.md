---
name: web-3d-assets
description: Companion skill for preparing and checking 3D asset files for websites. Gives delivery rules (source vs delivery copy, provenance, licences, budgets) and a dependency-free GLB audit script that reports triangles, draw calls, texture images, external URI dependencies, animations, extensions, bounding box and budget flags. Use together with the Professional 3D Website Builder skill chapter 10.
---

# Web 3D assets — checks before an asset ships

## 1. Purpose and scope

Use this skill when a website will load a real 3D file (GLB, glTF, splat, texture set) or when a generated model is a candidate for publication. It complements chapter 10 of the Professional 3D Website Builder skill and the tool commands in that skill's asset-pipeline reference file (v2.3).

It does two jobs:
1. A short delivery rule set (sections 2–4).
2. A dependency-free script, `scripts/glb_audit.py`, that measures a GLB file and flags budget problems before the browser sees it.

It does not replace a visual review, glTF-Validator, or a browser test.

## 2. Delivery rules

- Keep a **source** file and a **delivery** file. Never overwrite the source with an optimized copy.
- Write one provenance row per asset: file name, source (tool and model version, or author and URL), licence and date checked, input or prompt, processing commands. Keep it in `assets/CREDITS.md` or a JSON manifest.
- Check the licence of the exact asset: Poly Haven and ambientCG are CC0; Sketchfab is per model; paid standard-licence models usually may not be redistributed as extractable files. AI tools can restrict regions or plans.
- Prefer GLB with embedded textures for simple pages; external `.gltf` plus `.bin` plus textures only when caching or streaming needs it. Every external URI must be intentional, same-origin or CORS-enabled, and listed in the check.
- State one compression choice per asset (Draco or Meshopt for geometry; KTX2/Basis or WebP for textures) and confirm the loader and decoder files are served from your origin.
- Keep a poster or fallback for every asset; an asset that fails to load must not leave a blank stage.

## 3. The GLB audit script

`scripts/glb_audit.py` needs only Python 3 (no packages, no network). It reads the GLB header and JSON chunk and reports:

| Item | How it is measured | Limit of the method |
|---|---|---|
| Triangles | Index count ÷ 3 per triangle primitive; vertex count ÷ 3 when non-indexed | Sums all meshes in the file, including meshes not placed in the scene (upper bound) |
| Draw calls | Scene node instances × primitives per mesh | Upper bound; some engines batch or instance at run time |
| File size | Actual bytes on disk | Does not measure decode time or GPU memory |
| Bounding box | Union of POSITION accessor min/max | Local space; node transforms are not applied |
| Images and textures | Count, MIME types, embedded bytes vs external URIs | Does not measure decoded texture memory |
| Animations | Clip count, channel count, longest duration from sampler input `max` | Does not judge quality or looping |
| Extensions | `extensionsUsed`, `extensionsRequired`; Draco, Meshopt, KTX2 detection | Does not validate extension payloads |
| External dependencies | Buffers and images with non-`data:` URIs | Does not fetch or check CORS |

Default budget, profile `product` (Khronos 3D Commerce targets as starting points):

| Check | Warn | Fail |
|---|---|---|
| File size | > 3 MB | > 5 MB |
| Triangles | > 150,000 | > 250,000 |
| Draw calls | > 20 | > 100 |

Profile `scene` (a larger scene or world): warn at 15 MB / 1,000,000 triangles / 150 draw calls, fail at 40 MB / 3,000,000 triangles / 500 draw calls. Both files and thresholds are starting points to tune with `--max-mb`, `--max-tris`, and `--max-draw-calls`.

## 4. How to run

```
python scripts/glb_audit.py path/to/model.glb
python scripts/glb_audit.py path/to/model.glb --profile scene --max-tris 500000 --out reports/model-audit.json
```

Exit code 0 means no failed check; 2 means at least one budget failed; 1 means the file could not be read as a GLB.

## 5. Triage and common fixes

- **File size over budget:** run `gltf-transform inspect` to find the weight. Usually textures dominate. Convert to KTX2/Basis or WebP, resize textures to 2048 or 1024, then try geometry compression (Meshopt or Draco). Check lossy steps visually.
- **Triangles over budget:** `gltf-transform weld`, `join`, and `simplify` (lossy) or decimate in the source tool. Keep a proper LOD for far views.
- **Draw calls over budget:** merge static meshes sharing a material, use instancing for repeats, or remove hidden parts. Check that node hierarchies still expose the parts the interaction needs.
- **External dependencies:** either embed them or confirm the URL path, CORS headers, and cache policy. A missing texture is a silent visual failure.
- **Required extensions:** list each one and confirm the loader supports it. An unsupported required extension makes the file fail to load.
- **Warnings with a reason:** it is acceptable to ship a warning (for example a 4 MB hero model that you measured on target devices). Record the reason next to the audit output.

## 6. What the script cannot prove

Always list these as not verified unless done by other means: visual quality, art direction, correct scale in the world, material appearance, glTF validity (run glTF-Validator), extension payload correctness, CORS and caching behaviour, decode time, frame rate, GPU memory on a phone, licence clearance, and behaviour in a real renderer. Use `_skill-web-3d-qa/` for the page-level browser pass.

## 7. Files

- `SKILL.md` — this guide.
- `scripts/glb_audit.py` — the GLB audit script (Python 3 standard library only).
