# Changelog

## 2.3 — 2026-12-23

Adds rendering correctness and recovery practices for Three.js r170–r188, and an asset delivery toolchain reference. Facts checked on 23 December 2026.

### SKILL.md

- Version line updated; reference table lists `references/asset-pipeline.md`.
- 9.3: WebGL pass-chain rules (MSAA, `OutputPass` last, SMAA before / FXAA after output conversion, `EffectComposer` is WebGL only; `RenderPipeline` for WebGPURenderer).
- New 9.5: colour management and tone mapping, PMREM and `envMapIntensity`, shadow map types with `PCFSoftShadowMap` deprecated in r182 and removed in r186, CSM and `SunLight` fit, r170–r188 migration traps (`LightProbe` removed in r188, r187 viewport/scissor scaling, glTF loader extension list), WebGL context loss and restore, batching with `InstancedMesh`, `BatchedMesh`, `mergeGeometries`, and `LOD`.
- 10.2a: GLB audit step with the companion `glb_audit.py`.
- 10.4: pointer to the asset pipeline reference.
- Reference library: new "Asset toolchain and environment generation (checked 23 December 2026)" list.
- Version note at the end updated.

### New reference file

- `references/asset-pipeline.md` — source versus delivery copies, provenance record, glTF Transform commands, KTX2/Basis creation and `KTX2Loader`, glTF-Validator limits, Gaussian splat conversion (SOG, SPZ, LOD), asset source licences, AI world generation table (Marble, Skybox AI, HY-World 2.0, Genie 4, Tripo, Meshy), and a delivery checklist.

### Unchanged

- The four v2.1 reference files, `platform-state-2026.md`, and the skill folders v2.0, v2.1, v2.2.

## 2.2 — 2026-12-23

See `_skill-v2.2/CHANGELOG.md`.

## 2.1 — 2026-12-22

See `_skill-v2.1/CHANGELOG.md`.
