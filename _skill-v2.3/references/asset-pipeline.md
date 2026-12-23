# Asset delivery pipeline (checked 23 December 2026)

Load this file when you prepare a real model, texture set, splat capture, or generated world for a website. It turns the quality gates in `SKILL.md` section 10 into concrete tools, commands, and checks. Versions and prices change: verify with `--version` and the linked page before you rely on them.

## 1. Keep two copies of every asset

1. **Source:** the authored or generated file at full quality, with its provenance record. Never edit it in place for delivery.
2. **Delivery:** a derived file in `public/assets/` (or similar), validated, audited, and tested in the target browser.

Provenance record for each asset (one row per file in a `assets/CREDITS.md` or JSON manifest): file name, source (tool and model version, or author and URL), licence and the date you checked it, input files or prompt, date processed, and which tool commands produced the delivery file.

## 2. Mesh and texture pipeline with glTF Transform

`@gltf-transform/cli` 4.5.1 was the current npm release at check time (CLI docs showed 4.5.0; run `gltf-transform --version`). Install with `npm install --global @gltf-transform/cli@4.5.1`. Sources: https://gltf-transform.dev/cli and https://www.npmjs.com/package/@gltf-transform/cli

```
gltf-transform inspect input.glb                                  # scene graph, materials, sizes
gltf-transform dedup input.glb step1.glb                          # merge identical data
gltf-transform weld step1.glb step2.glb                           # merge close vertices
gltf-transform simplify step2.glb step3.glb --ratio 0.5 --error 0.001   # lossy; check visually
gltf-transform resize step3.glb step4.glb --width 2048 --height 2048    # texture bounds
gltf-transform etc1s step4.glb step5.glb                          # KTX2/Basis, smaller
gltf-transform uastc step4.glb step5-hq.glb                       # KTX2/Basis, higher quality
gltf-transform webp step4.glb step5-webp.glb                      # simpler alternative
gltf-transform meshopt step5.glb delivery.glb                     # geometry compression
gltf-transform draco step5.glb delivery-draco.glb                 # or Draco, pick one
gltf-transform prune delivery.glb delivery-final.glb              # remove unused data
```

All-in-one alternative: `gltf-transform optimize input.glb output.glb --compress draco --texture-compress webp`. Check the defaults with `gltf-transform help optimize`; they are not right for every asset.

Rules (checked by running gltf-transform 4.5.1 on 23 December 2026):
- Run **one command per step**. The CLI does not chain transforms in one call: `gltf-transform weld simplify dedup prune in.glb out.glb` fails with the `weld` synopsis. Give each command its own input and output file.
- `etc1s` and `uastc` in gltf-transform need the KTX-Software `ktx` program (4.4.0 or newer) on the PATH. Without it the command stops with `Command "ktx" not found`. Install KTX-Software, or use `webp`/`avif` instead.
- Measure the file and the first render after each lossy step (`--ratio` keeps that fraction of vertices). Observed on Khronos sample model DamagedHelmet (3.77 MB, 15,452 triangles): `webp` gave 1.82 MB; `optimize --compress draco --texture-compress webp` gave 1.34 MB; `resize --width 1024 --height 1024` gave 1.25 MB; `weld` then `simplify --ratio 0.5` then `dedup` then `prune` gave 3.68 MB and 12,378 triangles. On the tiny BoxTextured model (5.96 KB), `meshopt` made the file slightly larger (6.36 KB) because of compression overhead.
- Meshopt and Draco both need a decoder at run time. Compression shrinks transfer, not automatically decode time or GPU memory; measure on a phone.
- Use `inspect` after every change, not only at the end.
- Check the flags for your installed version with `gltf-transform help <command>`.

## 3. KTX2 / Basis Universal textures

Khronos KTX-Software now uses `ktx create` (successor to `toktx`):

```
ktx create --format R8G8B8A8_SRGB --generate-mipmap texture.png texture.ktx2
ktx create --format R8G8B8A8_SRGB --encode basis-lz texture.png texture.ktx2   # ETC1S
```

Legacy form still seen in pipelines: `toktx --t2 --encode basis-lz --genmipmap texture.ktx2 texture.png`. `basisu -ktx2 -file texture.png -output_file texture.ktx2` is another route. Sources: https://github.com/KhronosGroup/KTX-Software/blob/main/tools/ktxtools_mainpage.md, https://github.com/BinomialLLC/basis_universal

In Three.js use the addon `KTX2Loader`, set the transcoder path, and call `detectSupport(renderer)` before loading:

```js
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';
const ktx2 = new KTX2Loader().setTranscoderPath('/basis/').detectSupport(renderer);
```

The transcoder files must be served from your own origin. Source: https://threejs.org/docs/pages/KTX2Loader.html

## 4. Validation: what glTF-Validator proves

Khronos glTF-Validator checks glTF 2.0 structure and data: JSON and GLB structure, schema, references, buffers and accessors, animations, images, and supported extensions. Use the web build at https://github.khronos.org/glTF-Validator or the source at https://github.com/KhronosGroup/glTF-Validator (pin a release; I found no clearly labelled current stable version).

It does not prove that:
- the model looks right, fits the art direction, or performs well;
- unsupported extensions are correct. Observed with validator 2.0.0-dev.3.10 on 23 December 2026: Draco and Meshopt outputs validated with 0 errors, but the validator reported the extensions as `UNSUPPORTED_EXTENSION` (cannot validate); the DamagedHelmet sample also returned a real warning (`MESH_PRIMITIVE_GENERATED_TANGENT_SPACE`);
- compressed geometry is fully checked (an open Khronos issue, https://github.com/KhronosGroup/glTF-Validator/issues/235, reports checks missing inside Draco meshes).

Always validate in the target runtime as well. For a quick structural and budget check without network access, use `scripts/glb_audit.py` from the companion skill `_skill-web-3d-assets/`.

## 5. Gaussian splat delivery

Use a splat-specific format (SOG or SPZ) for web delivery, not mesh compression. PlayCanvas `@playcanvas/splat-transform` converts and packs:

```
npm install --global @playcanvas/splat-transform
splat-transform scene.ply scene.sog                      # recommended web delivery format
splat-transform scene.ply scene.spz                      # SPZ (writes v4 by default)
splat-transform scene.ply -s 0.5 -t 0,1,0 --filter-nan scene.sog
splat-transform source.ply -d 50% lod1.ply               # LOD steps for large scenes
splat-transform source.ply -l 0 lod1.ply -l 1 lod2.ply -l 2 lod3.ply -l 3 output/lod-meta.json --filter-nan
```

Sources: https://developer.playcanvas.com/user-manual/splat-transform/cli-reference and https://developer.playcanvas.com/user-manual/splat-transform/streamed-sog

- SOG is compact (PlayCanvas: typically 15–20× smaller than PLY) and lossy. Do not re-encode its internal data textures as lossy WebP; the SOG specification says that can corrupt values.
- SPZ (Niantic, https://github.com/nianticlabs/spz) is typically around 10× smaller than PLY. Version support differs between readers; PlayCanvas documents SPZ v3 and v4. Test with your exact viewer build.
- Rough Spark budgets: 1–2 M splats Android, 1–3 M iPhone, 1–5 M computers. Prefer streamed SOG or LOD above roughly one million splats.

## 6. Asset sources and licences

- **Poly Haven** (models, textures, HDRIs): CC0. Commercial use, changes, and redistribution are allowed without attribution. https://polyhaven.com/license
- **ambientCG** (textures, materials, HDRIs): CC0 1.0; no credit required. https://docs.ambientcg.com/license
- **Sketchfab:** the licence is per model. Check it on the download page: CC licences can include BY, NC, ND, or SA conditions. Paid "Standard" assets generally may not be redistributed or exposed as a standalone extractable file. https://sketchfab.com/licenses

Do not put a CC BY, NC, or ND asset in a delivery without acting on the condition. Credit text and links belong in the provenance record and, where the licence requires, on the page.

## 7. AI-generated worlds and environments (state at check time)

These tools do not produce the same thing. Match the output type to your pipeline before you pay.

| Tool | Output and export | Licensing and limits |
|---|---|---|
| World Labs Marble | Gaussian splats as SPZ or PLY, 360° panoramas, collider meshes as GLB; high-quality textured GLB meshes on eligible plans. Published sizes: about 2 M or 500 k splats, colliders about 100–200 k triangles, high-quality meshes about 600 k or 1 M triangles. | Free plan: generate but no export. Standard adds splat, panorama, and collider export; Pro adds high-quality mesh export and commercial rights. Listed prices at check time: Free, Standard $20/month, Pro $35/month, Max $95/month; prices can change. https://docs.worldlabs.ai/marble/export/specs |
| Skybox AI (Blockade Labs) | Mainly 360° skyboxes: equirectangular JPG/PNG, cube maps, depth maps, HDR/EXR. Short video previews (not generative video). Experimental GLB mesh export only for Model 3, not Model 4. | Commercial licensing and IP protection are listed on the Business tier, not lower tiers. https://docs.blockadelabs.com/api/skybox-exports.html |
| Tencent HY-World 2.0 | Text, image, or video inputs; outputs include `gaussians.ply`, point clouds, depth/normal maps, camera data, and optional MP4 renders; product page also lists 3DGS, mesh, point-cloud, and video export. | 2026 community licence excludes the EU, UK, and South Korea. https://github.com/Tencent-Hunyuan/HY-World-2.0 |
| Google Genie 4 | Real-time interactive video and audio stream, about 720p at 24 fps, sessions up to 120 s. Not a downloadable mesh, splat, or scene. | Paid-tier API billing (about $0.10 per second per the docs; end sessions explicitly); preview/limited access. https://aistudio.google.com/docs/models/genie-4 |
| Tripo, Meshy | Individual 3D assets (props, characters) and scene assembly; exports include GLB, FBX, OBJ, USDZ. Not a one-step export of a whole persistent world. | Meshy: paid-plan assets can be privately owned if source material is rights-cleared; free-plan models use CC BY 4.0 and need attribution. Check the licence for the exact plan and output. |

A generated world is starting material. Run it through the same gates as any other asset: inspect, audit, validate, check scale and collision, test on a phone, and check the region and plan terms in writing.

## 8. Delivery checklist for one asset

1. Source and delivery files both stored; provenance row written; licence checked and recorded.
2. `gltf-transform inspect` output reviewed; triangle count, draw calls, texture sizes, and file size within budget.
3. glTF-Validator shows no errors; compressed extensions understood and supported by the target loader.
4. `glb_audit.py` status is pass (or each warning has a written reason).
5. No external URI dependencies unless they are intentional and same-origin or CORS-enabled.
6. The asset renders in the target browser at mobile and desktop sizes; first-render time and frame rate measured on a real device where possible.
7. Fallback or poster shown if the asset fails or WebGL is unavailable.
