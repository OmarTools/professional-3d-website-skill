# Professional 3D Website Builder — skill v2.3

A provider-neutral AI skill for planning, art-directing, designing, engineering, and validating distinctive websites and interactive 3D experiences. v2.3 keeps the v2.1 research content and the v2.2 platform facts, and adds rendering correctness/recovery practices and an asset delivery toolchain reference (both checked on 23 December 2026).

## Contents

- `SKILL.md` — core skill: 23 chapters, workflow, quality gates, reference library.
- `references/creative-direction.md` — concept, composition, typography, finished-page review.
- `references/interaction-systems.md` — configurators, planners, editors, node graphs, persistence, browser test loop.
- `references/brand-systems.md` — existing brands, flexible and motion identities, identity QA.
- `references/generative-systems.md` — generative graphics, variable/kinetic typography, SVG illustration, rule-driven layouts.
- `references/platform-state-2026.md` — dated renderer, WebGPU, format, splat, budget, and accessibility facts with source links and a "how to re-check" table.
- `references/asset-pipeline.md` — source versus delivery files, provenance, glTF Transform and KTX2 commands, validator limits, splat conversion, licences, AI world generation, delivery checklist.
- `CHANGELOG.md` — what changed from v2.2 and why.

## What is new in v2.3

- 9.3: pass-chain order (`OutputPass`, SMAA, FXAA); `EffectComposer` is WebGL; `RenderPipeline` is the WebGPU/node pipeline.
- 9.5: colour management, tone mapping options, PMREM, shadow map deprecations (`PCFSoftShadowMap` removed in r186), `LightProbe` removed in r188, r187 render-target viewport/scissor change, WebGL context loss and restore, `InstancedMesh` / `BatchedMesh` / `mergeGeometries` / `LOD` rules.
- New reference file for the asset toolchain: glTF Transform commands, KTX2/Basis (`ktx create`, `KTX2Loader`), glTF-Validator limits, splat delivery (SOG, SPZ, LOD via `splat-transform`), Poly Haven / ambientCG / Sketchfab licences, and a table of AI world tools (Marble, Skybox AI, HY-World 2.0, Genie 4, Tripo, Meshy) with export types and licensing limits.

## Companion skills

- `_skill-web-3d-qa/` — 13-check Playwright browser harness (`scripts/qa_check.py`).
- `_skill-web-3d-assets/` — asset delivery rules plus `scripts/glb_audit.py`, a dependency-free GLB structure and budget checker.

## Validation

From the repository root: `python tools/validate_skill.py _skill-v2.3`.
