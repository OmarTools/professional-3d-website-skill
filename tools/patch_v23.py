"""Build _skill-v2.3 from _skill-v2.2: copy references and patch SKILL.md with rendering/resilience and asset-pipeline material."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
src_dir = ROOT / "_skill-v2.2"
out_dir = ROOT / "_skill-v2.3"
out_dir.mkdir(exist_ok=True)
(out_dir / "references").mkdir(exist_ok=True)

for f in (src_dir / "references").glob("*.md"):
    if f.name != "asset-pipeline.md":
        shutil.copyfile(f, out_dir / "references" / f.name)

s = (src_dir / "SKILL.md").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global s
    assert old in s, f"anchor not found: {old[:80]!r}"
    s = s.replace(old, new, count)

def insert_before(anchor, block):
    rep(anchor, block + anchor)

rep("Version 2.2. Reference files live in `references/` next to this file. Platform facts were checked on 23 December 2026; re-check `references/platform-state-2026.md` before you rely on a version number or a legal statement.",
    "Version 2.3. Reference files live in `references/` next to this file. Platform and toolchain facts were checked on 23 December 2026; re-check `references/platform-state-2026.md` and `references/asset-pipeline.md` before you rely on a version number, a price, or a legal statement.")

rep("| `references/platform-state-2026.md` | You choose a renderer, format, splat pipeline, performance budget, or accessibility target, or you use any version-specific fact |",
    "| `references/platform-state-2026.md` | You choose a renderer, format, splat pipeline, performance budget, or accessibility target, or you use any version-specific fact |\n| `references/asset-pipeline.md` | You prepare a real mesh, texture set, splat capture, or generated world for delivery: tools, commands, validation, budgets, licences, provenance |")

rep("Measure the cost of full-screen passes and render targets. Keep a low-cost rendering path.",
    """Measure the cost of full-screen passes and render targets. Keep a low-cost rendering path.

Pass-chain rules (WebGL, Three.js):
- Request MSAA at renderer creation (`antialias: true`) for simple scenes; use an `EffectComposer` chain only when an effect earns its cost.
- End the `EffectComposer` chain with `OutputPass` so tone mapping and colour-space conversion apply once. Pass order matters: SMAA runs before `OutputPass`; FXAA needs sRGB input and runs after output conversion.
- `EffectComposer` is the WebGL 2 pipeline. For `WebGPURenderer`, use the node-based `RenderPipeline` (for example SSAO/GTAO, FXAA/SMAA nodes, TAA upscaling). Do not assume WebGL passes are a drop-in switch.""")

insert_before("# 10. Asset creation and production pipeline", """## 9.5 Rendering correctness and recovery (Three.js r170–r188)

Facts checked 23 December 2026 against the Three.js docs and migration guide; confirm against the version you pinned.

Colour and tone:
- Leave `renderer.outputColorSpace` at its default `SRGBColorSpace`. Tag colour (albedo) textures as `SRGBColorSpace`; keep data textures (normal, roughness, metalness, AO, masks) as `NoColorSpace`. HDR/EXR environments are linear data.
- Available tone mappings: `NoToneMapping` (default), `LinearToneMapping`, `ReinhardToneMapping`, `CineonToneMapping`, `ACESFilmicToneMapping`, `AgXToneMapping`, `NeutralToneMapping`. Choose one on purpose and tune materials against the final output, not in isolation.

Environment lighting:
- Three.js preprocesses environment maps with `PMREMGenerator`; assign the result to `scene.environment` and balance it with `envMapIntensity` instead of arbitrary exposure changes.
- r188 removed renderer and shader support for `LightProbe` and removed `iblIrradiance` (environment irradiance moved to `irradiance`). Do not build a new lighting path on `LightProbe`.

Shadows:
- `PCFSoftShadowMap` was deprecated in r182 and its old code was removed in r186. Use `PCFShadowMap` (filtered, general), `VSMShadowMap`, or `BasicShadowMap` (fastest, unfiltered) according to need.
- Cascaded shadow maps cover large scenes: the `CSM` addon for WebGL, `CSMShadowNode` for `WebGPURenderer`, and `SunLight` for sun-plus-cascade setups. `SunLight` is a poor fit for small, bounded product scenes; a single tuned shadow camera is cheaper.

Migration traps in r170–r188:
- r170: `Material.type` became immutable; texture mipmaps are generated whenever `generateMipmaps` is true.
- r176: `Luminance`/`LuminanceAlpha` formats removed. r178: `reverseDepthBuffer` renamed `reversedDepthBuffer`.
- r187: `WebGLRenderer.setViewport()` and `setScissor()` no longer multiply by pixel ratio when a render target is bound. Audit custom render-target code.
- glTF `GLTFLoader` lists `KHR_materials_anisotropy`, `dispersion`, `iridescence`, and `transmission`; `sheen` is listed for the exporter, not for the loader. Do not assume loader support from the material class alone.

Context loss and recovery:
- Listen for `webglcontextlost` at the application level: call `preventDefault()` only if you intend to restore, stop the loop, and show a calm message or the static fallback. On `webglcontextrestored`, rebuild app-owned GPU resources (render targets, manually uploaded textures, custom buffers) and resume. Three.js restores its own internal state, not your application state.
- `renderer.forceContextLoss()` and `forceContextRestore()` are test helpers for simulating loss, not a recovery mechanism.

Batching and culling:
- `InstancedMesh`: many copies of the same geometry and material, different transforms.
- `BatchedMesh`: many different geometries sharing a material, one draw call per batch, per-object frustum culling.
- `BufferGeometryUtils.mergeGeometries()`: static compatible geometries only; it returns `null` when attributes do not match. Do not merge away independent transforms, visibility, or material changes you still need.
- `LOD` switches by camera distance. Keep bounding volumes correct after you edit geometry or instance matrices, or frustum culling removes visible objects.

""")

rep("Validate exports in the browser. Keep a mapping between application IDs and model node/feature identifiers.",
    "Validate exports in the browser. Keep a mapping between application ID and model node/feature identifiers. Tool commands, compression choices, validator limits, splat conversion, licence checks, and a per-asset delivery checklist are in `references/asset-pipeline.md`.")

rep("- Splats: check which file format the renderer accepts (PLY, SPZ, SOG), the compressed size, and the splat count against the device budget. Stream or use LOD for large captures.",
    "- Splats: check which file format the renderer accepts (PLY, SPZ, SOG), the compressed size, and the splat count against the device budget. Stream or use LOD for large captures.\n- GLB files: run the companion skill's `glb_audit.py` (from `_skill-web-3d-assets/`) for triangle, primitive, extension, external-URI, and budget checks, and glTF-Validator for structure. Neither proves the model looks right.")

insert_before("## Research and design\n", """## Asset toolchain and environment generation (checked 23 December 2026)
- glTF Transform CLI: https://gltf-transform.dev/cli
- Khronos glTF-Validator: https://github.khronos.org/glTF-Validator
- Khronos KTX-Software tools (`ktx create`): https://github.com/KhronosGroup/KTX-Software/blob/main/tools/ktxtools_mainpage.md
- Three.js KTX2Loader: https://threejs.org/docs/pages/KTX2Loader.html
- PlayCanvas SplatTransform CLI: https://developer.playcanvas.com/user-manual/splat-transform/cli-reference
- SOG format specification: https://developer.playcanvas.com/user-manual/gaussian-splatting/formats/sog
- Niantic SPZ: https://github.com/nianticlabs/spz
- Poly Haven licence (CC0): https://polyhaven.com/license
- ambientCG licence (CC0): https://docs.ambientcg.com/license
- Sketchfab licences: https://sketchfab.com/licenses
- World Labs Marble export specs: https://docs.worldlabs.ai/marble/export/specs
- Blockade Labs Skybox AI export types: https://docs.blockadelabs.com/api/skybox-exports.html
- Tencent HY-World 2.0: https://github.com/Tencent-Hunyuan/HY-World-2.0
- Google Genie API docs: https://aistudio.google.com/docs/models/genie-4
- Three.js migration guide (r170–r188): https://github.com/mrdoob/three.js/wiki/Migration-Guide

""")

rep("Version 2.2 adds checked platform facts (23 December 2026) and does not change the v2.1 research content.",
    "Version 2.3 adds rendering correctness and recovery practices for Three.js r170–r188 (section 9.5, pass-chain rules in 9.3) and an asset delivery toolchain reference, both checked on 23 December 2026. Version 2.2 adds checked platform facts (23 December 2026) and does not change the v2.1 research content.")

out = out_dir / "SKILL.md"
out.write_text(s, encoding="utf-8", newline="\n")
print("v2.3 SKILL.md chars:", len(s), "lines:", s.count("\n") + 1)
