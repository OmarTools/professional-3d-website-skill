# Professional 3D Website Skill — research, audit, v2.1–v2.3, and benchmark

This repository holds a separate piece of work from the earlier `website-skill-benchmark` project. It audits a supplied 3D website skill against its own research, rebuilds the skill as v2.1, uses v2.1 to build and test one new 3D website, then adds current (December 2026) platform facts (v2.2), rendering and asset-pipeline practices (v2.3), and two companion skills with runnable checks.

## Contents

| Path | What it is |
|---|---|
| `_skill-v2.0/` | The supplied skill, unchanged (`SKILL.md` 86,431 bytes, `README.md`). |
| `_skill-v2.1/` | Rebuilt skill: `SKILL.md` plus four on-demand reference files, `README.md`, `CHANGELOG.md`. |
| `_skill-v2.2/` | v2.1 plus current platform and standards facts (checked 23 December 2026): `SKILL.md`, five reference files, `README.md`, `CHANGELOG.md`. |
| `_skill-v2.3/` | v2.2 plus rendering correctness/recovery rules for Three.js r170–r188 and an asset delivery toolchain reference: `SKILL.md`, six reference files, `README.md`, `CHANGELOG.md`. |
| `_skill-web-3d-qa/` | Companion skill: `SKILL.md` and `scripts/qa_check.py`, a 13-check Playwright browser harness. |
| `_skill-web-3d-assets/` | Companion skill: `SKILL.md` and `scripts/glb_audit.py`, a dependency-free GLB structure and budget checker. |
| `research/Research 3D Website Skill.md` | The supplied research transcript, unchanged (1,066,540 characters, 55 messages, sections 1–222). |
| `reports/research-reading-notes.md` | Reading notes for the whole research file (13 blocks). |
| `reports/skill-audit.md` | Audit: what v2.0 carries from the research, what it misses, what v2.1 changes, checks and limits. |
| `reports/v2.1-benchmark.md` | How v2.1 was applied to the benchmark site, the QA evidence, and the result. |
| `reports/qa-tide-clock.json` | Raw browser check results for the benchmark site (`tools/capture_tide_clock.py`). |
| `reports/v2.2-upgrade.md` | What the December 2026 research found, v2.2 changes, the new QA skill, and the defects its first runs found. |
| `reports/v2.3-upgrade.md` | Rendering and asset-toolchain research, v2.3 changes, the asset skill, and the `glb_audit.py` self-test. |
| `reports/verification-round.md` | Negative test of the QA harness (broken page caught) and a real run of gltf-transform, glTF-Validator, and `glb_audit.py` on Khronos sample GLBs. |
| `reports/qa-negative-test.json` | Raw result of the QA harness on the deliberately broken test page (9 expected fails, exit 2). |
| `reports/v2.3-benchmark-nocturne.md` | How v2.3 was applied to the Nocturne motion site, the QA evidence, defects fixed, and limits. |
| `reports/qa-nocturne.json` | Raw QA-harness result for Nocturne (13 pass, 0 fail, 0 warn). |
| `reports/qa-harness-tide-clock.json` | Result of the companion QA harness on the benchmark site (13 pass, 0 fail, 0 warn). |
| `sites/tide-clock/` | Benchmark site 1: Orrin Tidal Instruments, a fictional tide-clock studio (built with v2.1). |
| `sites/nocturne/` | Benchmark site 2: Nocturne, a fictional motion studio; kinetic type, moving sculpture, tempo control (built with v2.3). |
| `screenshots/nocturne/`, `screenshots/nocturne-qa/` | Chapter screenshots and QA-harness screenshots for Nocturne. |
| `screenshots/tide-clock/` | Desktop, mobile, reduced-motion, and no-JavaScript screenshots. |
| `screenshots/qa-harness/` | Screenshots taken by the QA harness (desktop, mobile, reduced motion, no JavaScript). |
| `tools/` | Validation, coverage probe, reproducible v2.1 build, and browser capture scripts. |

## Headline results

- The supplied v2.0 skill implements research up to about section 149 and sections 208–222 (environment chapter), but leaves out most of sections 150–207: interaction systems and editors, persistence, narrative storytelling, creative exploration, composition, typography, generative visual systems, brand identity systems, motion identity, and dynamic identity testing.
- Evidence: `tools/check_coverage.py` probes 50 topics with 218 terms. v2.0 finds 91. v2.1 (SKILL.md + references) finds 200. The 18 left are synonyms or wording differences, not missing topics.
- v2.1 keeps the v2.0 text, adds new subsections to chapters 3, 4, 5, 13, 14, 19, 20, 21, and 22, and moves detail into four reference files that are loaded only when a project needs them.
- v2.2 adds dated platform facts the research file could not contain: Three.js r188 and `WebGPURenderer` status, R3F v9/v10, WebGPU shipping versions, Gaussian-splat renderers and budgets, AI-generated asset gates and license caveats, glTF extension and 3D Tiles status, Core Web Vitals and delivery budgets, WCAG 2.2 and European Accessibility Act scope.
- The new companion skill `_skill-web-3d-qa/` ran on the benchmark site: first run found two real mobile tap-target defects (a 22 px label and a 17 px link); both were fixed in CSS; the final run passed 13 of 13 checks.
- Verification round: the QA harness caught all nine intended faults on a deliberately broken page; gltf-transform 4.5.1 and glTF-Validator 2.0.0-dev.3.10 ran on three Khronos sample GLBs. Two reference corrections came out of it: the CLI does not chain transforms in one call, and `etc1s`/`uastc` need KTX-Software installed. `glb_audit.py` matched validator triangle counts on the real files.
- Second benchmark: `sites/nocturne/`, a kinetic motion-studio page built with v2.3. The QA harness gives 13 pass, 0 fail, 0 warn; two real defects were found and fixed during capture (spaces lost in the split hero heading; an opaque `main` hiding the mobile sculpture band), and the harness gained a retry for slow first frames.
- v2.3 adds Three.js r170–r188 rendering rules (colour and tone mapping, shadows, `PCFSoftShadowMap` removed in r186, `LightProbe` removed in r188, pass-chain order, WebGL context loss, batching) and `references/asset-pipeline.md` (glTF Transform and KTX2 commands, validator limits, splat delivery, licences, AI world tools). The new `_skill-web-3d-assets/` skill adds `glb_audit.py`, tested on synthetic GLB files: pass, warning, budget fail, and unreadable file cases all returned the expected exit codes.
- v2.1 was then used to build `sites/tide-clock/`: procedural Three.js geometry, a printed canvas dial, three selectable parts, an exploded view, a working gear-train view, a three-finish configurator saved to `localStorage`, a chapter-based camera, keyboard control, reduced-motion and no-WebGL/no-JavaScript fallbacks.

## Run the benchmark sites

```bash
python -m http.server 8137 --directory sites/tide-clock      # http://127.0.0.1:8137/
python -m http.server 8140 --directory sites/nocturne        # http://127.0.0.1:8140/
```

Nocturne controls: scroll through four chapters (the accent colour and the particle shell answer); move the pointer to lean the sculpture; drag (mouse) to throw it into a spin; change Tempo; use Pause/Play motion. Reduced motion starts it paused; without WebGL or JavaScript the text remains.

Both sites use no build step. Each vendors Three.js r170 at `vendor/three.module.js` with its MIT licence (`THREE-LICENSE.txt`); there are no other dependencies and no network requests.

Controls: scroll to move between chapters; drag the instrument to tilt it; click a part in the 3D view or use the part buttons (keyboard accessible); use "Show the parts apart"; run or pause the movement and change its speed; choose a finish. Append `?qa=1` for the deterministic capture mode (pixel ratio 1, instant transitions).

## Run the tools

```bash
python tools/validate_skill.py _skill-v2.0
python tools/validate_skill.py _skill-v2.1
python tools/validate_skill.py _skill-v2.2
python tools/validate_skill.py _skill-v2.3
python tools/validate_skill.py _skill-web-3d-qa
python tools/validate_skill.py _skill-web-3d-assets
python tools/check_coverage.py _skill-v2.0
python tools/check_coverage.py _skill-v2.1
python tools/check_coverage.py _skill-v2.2
python tools/check_coverage.py _skill-v2.3
python tools/patch_v21.py          # rebuild _skill-v2.1/SKILL.md from the v2.0 snapshot
python tools/patch_v22.py          # rebuild _skill-v2.2/SKILL.md from the v2.1 snapshot
python tools/patch_v23.py          # rebuild _skill-v2.3/SKILL.md from the v2.2 snapshot
python tools/capture_tide_clock.py # screenshots + reports/qa-tide-clock.json (Playwright Chromium)
python tools/capture_nocturne.py   # chapter screenshots for sites/nocturne

# companion QA harness (with the site server running on 127.0.0.1:8137):
python _skill-web-3d-qa/scripts/qa_check.py --url http://127.0.0.1:8137/ --out reports/qa-harness.json --shots screenshots/qa-harness

# asset audit (dependency-free; test file generator writes to reports/_audit-test):
python _skill-web-3d-assets/scripts/glb_audit.py path/to/model.glb --out reports/model-audit.json
python tools/test_glb_audit.py && python _skill-web-3d-assets/scripts/glb_audit.py reports/_audit-test/cube.glb

# negative test of the QA harness (writes reports/_qa-negative-test/, serve it and run qa_check against it):
python tools/test_qa_negative.py
```

## Honest limits

- Orrin Tidal Instruments and the Haldon tide clock are invented for this study. No real business, product, measurement, or quote is claimed. The tide-hand ratio (one turn per 12 h 25 min) is the only real-world fact used, and the site says its motion is illustrative.
- All browser checks ran in headless Chromium with software WebGL (SwiftShader) on this machine. No physical phone, Safari, Firefox, or real GPU was tested.
- The coverage probe is a keyword check, not a semantic proof. See `reports/skill-audit.md`.
- The QA harness checks one page load in headless Chromium: it does not replace interaction tests, manual review, or real-device testing. See `_skill-web-3d-qa/SKILL.md` section 5 and `reports/v2.2-upgrade.md` section 6.
- Platform facts in v2.2 were checked on 23 December 2026 from official and project sources. Re-check them before relying on them; the reference file has a "how to re-check" table.
- Nocturne's drag-to-spin, pointer lean, tempo slider, and context-loss handler were not exercised by an automated test; no real GPU, phone, Safari, Firefox, or screen reader was used. See `reports/v2.3-benchmark-nocturne.md` section 5.
- The asset toolchain commands in v2.3 come from official docs and were not executed on this machine. `glb_audit.py` was tested only on synthetic uncompressed cube files, not on real compressed or animated models. See `reports/v2.3-upgrade.md` section 6.
- Screenshots taken under software WebGL can differ slightly in shading from a hardware GPU.
