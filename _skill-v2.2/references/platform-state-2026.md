# Platform and standards state (checked 23 December 2026)

Load this file when you choose a renderer, a delivery format, a performance target, or an accessibility target. Every fact below has a date because platform facts change. Re-check the linked source before you rely on a version number or a legal statement. Section 9 shows where to look.

## 1. Renderers and frameworks

- **Three.js:** latest release is **r188 (`three@0.188.0`)**, published 21 December 2026. Releases are roughly monthly but not fixed; gaps between releases have ranged from about five weeks to almost three months. Source: https://github.com/mrdoob/three.js/releases
- **`WebGPURenderer`:** the official manual still describes it as experimental and notes that it improves with each release. It is not the default renderer in Three.js. It tries WebGPU and falls back to a WebGL 2 backend. TSL (Three Shading Language) is the JavaScript shader language that Three.js compiles to WGSL or GLSL for the active backend. Source: https://threejs.org/manual/pages/webgpurenderer
- **`WebGLRenderer`:** still maintained and recommended for pure WebGL 2 work, but Three.js does not plan major new features for it; project focus is the WebGPU renderer. WebGL 1 support was removed in r163. Source: https://github.com/mrdoob/three.js/wiki/Migration-Guide
- **React Three Fiber:** stable major is **v9** (current release 9.8.2). v9 supports React `>=19 <19.4` and three.js `>=0.156`. **v10 is in beta** (`10.0.0-beta.1`, 5 December 2026); it supports React `>=19 <19.4`, three.js `>=0.185.0`, and renders with `WebGPURenderer` by default with a WebGL 2 fallback. Sources: https://registry.npmjs.org/@react-three/fiber and https://r3f.docs.pmnd.rs/next/getting-started/installation

Rule of thumb: for broad reach, use `WebGLRenderer` plus Three.js r18x with pinned versions. Use `WebGPURenderer` only when a feature needs it, and test both backends.

## 2. WebGPU in browsers

| Browser | Status by late 2026 |
|---|---|
| Chrome | Shipped by default in Chrome 113 (macOS, Windows, ChromeOS). Android support from Chrome 121 on supported devices. Linux support depends on hardware and driver. |
| Edge | Chromium implementation, from version 113 on desktop; platform and GPU dependent. |
| Safari | Shipped in Safari 26 (15 September 2025) on macOS, iOS, iPadOS, and visionOS 26, enabled by default. |
| Firefox | Shipped on Windows from Firefox 141; Apple Silicon Macs from Firefox 145 on macOS 26+, broadened in Firefox 147. Linux, Intel Macs, and Android remain in progress. |

Sources: https://github.com/gpuweb/gpuweb/wiki/Implementation-Status, https://webkit.org/blog/17333/webkit-features-in-safari-26-0/, https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/147

Support is shipped across the major engines but still uneven by platform, GPU, and driver. Feature-detect (`navigator.gpu`) and keep a WebGL 2 path or a static fallback where reach matters.

## 3. Formats, glTF extensions, 3D Tiles, WebXR

- **Ratified glTF 2.0 extensions:** `KHR_animation_pointer`, `KHR_interactivity` (ratified 28 August 2026; embeds behaviour graphs), `KHR_gaussian_splatting` (listed as ratified; release candidate announced 3 February 2026), `KHR_draco_mesh_compression`, `EXT_meshopt_compression`. Source: https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md
- **Not ratified:** `KHR_meshopt_compression` is a release candidate. Splat compression proposals SPZ and L-GSC are drafts. Check the exact extension a renderer and an exporter support before you promise compressed splats in glTF.
- **3D Tiles:** **3D Tiles 1.1** remains the approved OGC Community Standard. **3D Tiles 2.0** is only a proposed Community Standard work item, opened for public comment on 2 July 2026. Sources: https://www.ogc.org/standards/3dtiles and https://www.ogc.org/requests/ogc-seeks-public-comment-on-proposed-3d-tiles-2-0-community-standard-work-item
- **WebXR Device API:** W3C Candidate Recommendation Draft, 4 December 2026; not a W3C Recommendation. Source: https://www.w3.org/TR/webxr/
- **visionOS Safari:** supports immersive WebXR; Apple described it as immersive-only (no immersive AR) at its June 2026 group lab. Safari 27.3 (14 December 2026) notes a WebXR hit-testing fix; that does not establish immersive AR. Sources: https://developer.apple.com/videos/play/wwdc2026/8004/ and https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes

## 4. 3D Gaussian splats

- Renderers: **Spark** integrates splats into Three.js (WebGL 2; loads PLY, SPZ, SOG, SPLAT, KSPLAT; Spark 2.0 adds view-dependent LOD); **CesiumJS** streams splats through 3D Tiles with spatial LOD; **PlayCanvas / SuperSplat** use SOG for web delivery and offer an embeddable viewer.
- Compression: SOG is typically 15–20× smaller than PLY (lossy quantization, per PlayCanvas); Khronos reports SPZ can reduce PLY size by up to 90% depending on attributes and quality. Sources: https://developer.playcanvas.com/user-manual/gaussian-splatting/formats/sog and https://www.khronos.org/blog/khronos-ogc-and-geospatial-leaders-add-3d-gaussian-splats-to-the-gltf-asset-standard
- Rough budgets from Spark: 1–2 million splats on Android, 1–3 million on iPhone, 1–5 million on computers. Treat these as starting points, not guarantees; overlap and fill rate can limit performance below those counts. Stream or use LOD for large scenes; do not download one huge scene. Sources: https://sparkjs.dev/docs/performance and https://cesium.com/blog/2026/04/27/3d-gaussian-splats-lod/

## 5. AI-generated 3D assets

Generated models are drafts until proven otherwise. Pin the tool and model version that made each asset, keep the prompt and reference, and run the checks in `SKILL.md` section 10.2a.

| Tool | Facts to know | Checks |
|---|---|---|
| Tripo | API documents triangle and quad output; quad output forces FBX. `auto_size` is off by default. Auto-rigging is a separate step. | Scale, units, orientation, topology, UVs, texture export, rig fit. |
| Meshy | Smart Topology returns triangles with target counts up to 30,000 or 15,000 depending on model. Rigging API limit is 380,000 triangles and requires a character facing +Z. | Disconnected or fused parts, scale, forward axis, UV quality, deformation. A count under the limit does not prove good rig topology. |
| Hunyuan3D 2.1 | Shape generation and texture synthesis are separate. Community license excludes the EU, UK, and South Korea and has other conditions. | Output topology and UVs; license before any public use. |
| Rodin / Hyper3D | Exports GLB, FBX, OBJ, USDZ; rigging documented. | Topology, UVs, material embedding, rig quality, commercial rights for the exact plan. |

Sources: https://developers.tripo3d.ai/en/docs/generation-image-to-model, https://docs.meshy.ai/en/api/v2/rigging, https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE, https://hyper3d.ai/legal/copyright-license

Rights in the output do not automatically clear rights in the input, and generated output is not guaranteed unique. Record the source and the license for every published asset.

## 6. Animation libraries and physics

- **GSAP:** free for commercial website use, including plugins, under its Standard license since version 3.13 (announced 30 April 2025; Webflow acquired GreenSock in October 2024). The license still restricts use inside competing visual animation-builder products. Sources: https://gsap.com/blog/3-13 and https://gsap.com/standard-license
- Other options: Motion (React/JS/Vue interface motion), Anime.js (framework-free), Rive (state-machine animation with a web runtime). Check each license and release before choosing.
- **Rapier:** JavaScript 3D package `@dimforge/rapier3d` at 0.21.0; soft bodies (cloth, ropes, deformable bodies) arrived in the 0.36 Rust engine release with JavaScript bindings. Test WASM download, startup, and frame cost on mobile. Sources: https://www.npmjs.com/package/@dimforge/rapier3d and https://rapier.rs/

## 7. Performance budgets and Core Web Vitals

Core Web Vitals (stable metrics; no threshold change found for 2026; assess at the 75th percentile, separately for mobile and desktop):

| Metric | Good | Poor |
|---|---:|---:|
| LCP (largest contentful paint) | ≤ 2.5 s | > 4 s |
| INP (interaction to next paint) | ≤ 200 ms | > 500 ms |
| CLS (cumulative layout shift) | ≤ 0.1 | > 0.25 |

Sources: https://web.dev/articles/vitals and https://web.dev/defining-core-web-vitals-thresholds. CrUX began adding experimental soft-navigation metrics in October 2026; these are not replacement metrics.

Starting budgets to test (not browser limits):

- Lighthouse: aim for total page transfer under **1,600 KiB**; it flags pages above 5,000 KiB. A 3D page gets no special allowance. https://developer.chrome.com/docs/lighthouse/performance/total-byte-weight
- Khronos 3D Commerce publishing targets for one product model: **≤ 3 MB**, **≤ 150,000 triangles** for mobile AR/catalogue, **≤ 250,000 triangles** for desktop view, under 20 draw calls for the mobile target. https://github.com/KhronosGroup/3DC-Asset-Creation/blob/main/asset-creation-guidelines-1.0/full-version/sec99_PublishingTargets/PublishingTargets.md
- PlayCanvas gives 100–200 draw calls as a rough low-end mobile figure; a product viewer on a content page should aim much lower. https://developer.playcanvas.com/en/user-manual/optimization/guidelines
- Textures sampled by the 3D renderer: KTX2 / Basis Universal where supported. Page images and posters: AVIF or WebP. https://www.khronos.org/news/press/khronos-ktx-2-0-textures-enable-compact-visually-rich-gltf-3d-assets

There is no universal safe triangle, draw-call, or splat maximum. Measure on target devices.

## 8. Accessibility standards and law

- **WCAG 2.2** is a W3C Recommendation dated 12 December 2024 and is the current target. **WCAG 3.0** is a Working Draft (latest 10 September 2026), not a conformance standard. Sources: https://www.w3.org/TR/WCAG22/ and https://www.w3.org/TR/wcag-3.0
- **European Accessibility Act** (Directive (EU) 2019/882) applies from 28 June 2025. It covers specific consumer services (for example e-commerce, consumer banking, electronic communications, access to audiovisual media services, and specified passenger-transport services and their websites, apps, ticketing, and travel information), not every website. Microenterprises providing services are excluded, with further exceptions for certain pre-June-2025 files, archives, and third-party content. Annex I requires services to be perceivable, operable, understandable, and robust; the Directive does not simply say "conform to WCAG 2.2". https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
- **EN 301 549:** the European Commission's standards guidance (23 November 2026) lists v2.1.2 and **v3.2.1** as harmonised. EN 301 549 v4.1.1 was published in September 2026 and adopts WCAG 2.2, but it is not yet cited as harmonised. https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation
- National law and enforcement differ by member state. This is a summary for awareness, not legal advice.

## 9. How to re-check

| Fact | Where to look |
|---|---|
| Three.js version and changes | `npm view three version`; https://github.com/mrdoob/three.js/releases; migration guide wiki |
| R3F version and peer dependencies | `npm view @react-three/fiber version peerDependencies` |
| WebGPU support | https://github.com/gpuweb/gpuweb/wiki/Implementation-Status; caniuse.com/webgpu |
| glTF extensions | https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md |
| 3D Tiles | https://www.ogc.org/standards/3dtiles |
| WebXR | https://www.w3.org/TR/webxr/ and Apple WebKit release notes |
| Core Web Vitals | https://web.dev/articles/vitals |
| WCAG and EAA | https://www.w3.org/TR/WCAG22/; EUR-Lex Directive 2019/882; EU Commission WAD standards page |
| Rapier | `npm view @dimforge/rapier3d version`; https://rapier.rs/ |

When a fact here is older than about three months, treat it as unverified and check again before you use it in a decision or a client deliverable.
