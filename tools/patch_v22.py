"""Build _skill-v2.2 from _skill-v2.1: copy reference files and patch SKILL.md with checked 2026 platform facts."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
src_dir = ROOT / "_skill-v2.1"
out_dir = ROOT / "_skill-v2.2"
out_dir.mkdir(exist_ok=True)
(out_dir / "references").mkdir(exist_ok=True)

# Copy existing references unchanged; platform-state-2026.md is authored directly in _skill-v2.2
for f in (src_dir / "references").glob("*.md"):
    if f.name != "platform-state-2026.md":
        shutil.copyfile(f, out_dir / "references" / f.name)

s = (src_dir / "SKILL.md").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global s
    assert old in s, f"anchor not found: {old[:70]!r}"
    s = s.replace(old, new, count)

def insert_before(anchor, block):
    rep(anchor, block + anchor)

rep("Version 2.1. Reference files live in `references/` next to this file.",
    "Version 2.2. Reference files live in `references/` next to this file. Platform facts were checked on 23 December 2026; re-check `references/platform-state-2026.md` before you rely on a version number or a legal statement.")

rep("Read the four reference files when the project needs them. Do not load all of them by default.",
    "Read the reference files when the project needs them. Do not load all of them by default.")

rep("| `references/generative-systems.md` | The project needs generative graphics, variable or kinetic typography, SVG illustration, or rule-driven layouts |",
    "| `references/generative-systems.md` | The project needs generative graphics, variable or kinetic typography, SVG illustration, or rule-driven layouts |\n| `references/platform-state-2026.md` | You choose a renderer, format, splat pipeline, performance budget, or accessibility target, or you use any version-specific fact |")

rep("| Static cinematic sequence | Video, image sequence, or rendered imagery with HTML controls |",
    "| Static cinematic sequence | Video, image sequence, or rendered imagery with HTML controls |\n| Real-world place or object captured as a 3D Gaussian splat | A splat-capable renderer (three.js with Spark, CesiumJS, PlayCanvas/SuperSplat); check compression and device budgets |")

rep("""Verify current browser support, library compatibility, shader behavior, post-processing support, and fallback requirements. Three.js `WebGPURenderer` can use a WebGL 2 backend when WebGPU is unavailable, but that does not guarantee every custom effect or dependency behaves identically on both backends. Test both paths.""",
    """Verify current browser support, library compatibility, shader behavior, post-processing support, and fallback requirements.

State checked on 23 December 2026 (details and links in `references/platform-state-2026.md`):
- Three.js `WebGPURenderer` is still described as experimental in the official manual. It tries WebGPU and falls back to a WebGL 2 backend. `WebGLRenderer` remains maintained and recommended for pure WebGL 2 projects; Three.js removed WebGL 1 support in r163.
- WebGPU has shipped in Chrome and Edge since version 113, in Safari 26 on Apple platforms (September 2025), and in Firefox 141 on Windows and 145–147 on Apple Silicon Macs. Linux, Intel Macs, Android Firefox, and some mobile devices are still incomplete.
- React Three Fiber v9 is stable (React 19, three.js 0.156+). v10 is in beta and renders with `WebGPURenderer` by default, with a WebGL 2 fallback.

A WebGL 2 fallback does not guarantee that every custom shader, post-processing pass, or dependency behaves identically on both backends. Test both paths.""")

rep("Do not let multiple systems write to the same property. Establish one owner or one explicit composition controller for every animated transform.",
    """GSAP, including its formerly paid plugins, is free for commercial website use under its Standard license since version 3.13 (April 2025). The license still restricts use inside competing visual animation-builder products; check the current license before use. Motion, Anime.js, and Rive are alternatives for interface and state-machine motion, not 3D renderers.

Do not let multiple systems write to the same property. Establish one owner or one explicit composition controller for every animated transform.""")

rep("Use authored hero assets when exact proportions, moving components, manufacturing logic, or brand details matter. Use procedural generation for repeatable systems and controlled variation. Use AI-generated assets for concept exploration, secondary props, or production candidates that pass review.",
    "Use authored hero assets when exact proportions, moving components, manufacturing logic, or brand details matter. Use procedural generation for repeatable systems and controlled variation. Use AI-generated assets for concept exploration, secondary props, or production candidates that pass review. For every generated or captured asset, record the tool and model version, the prompt or source capture, and the license terms.")

insert_before("## 10.3 Preserve manufacturing and architectural logic", """### 10.2a Additional gates for AI-generated and captured assets

Apply these before an AI-generated model or a Gaussian splat enters a page:

- The file opens and renders in the target browser; record triangle or splat count, dimensions and units, origin and forward axis, normals, UV coverage, material slots, and whether textures are embedded.
- For rigged or animated assets: check skeleton orientation, weights, deformation, and clip list. A triangle count under a tool's rigging limit does not prove good rig topology.
- Check real-world scale: some generation APIs leave automatic sizing off by default.
- Splats: check which file format the renderer accepts (PLY, SPZ, SOG), the compressed size, and the splat count against the device budget. Stream or use LOD for large captures.
- Rights: confirm the tool's license permits your use and region. For example, the Hunyuan3D 2.1 community license excludes the EU, UK, and South Korea. Rights in the output do not automatically clear rights in the input, and generated output is not guaranteed unique.

""")

rep("- SensorThings or other suitable APIs: observations and sensor data.\n\nThese formats are complementary, not interchangeable.",
    """- SensorThings or other suitable APIs: observations and sensor data.
- 3D Gaussian splats: `KHR_gaussian_splatting` is ratified in the glTF registry; SOG (PlayCanvas) and SPZ are common compressed web formats. Compression proposals in glTF (SPZ, L-GSC) are still drafts, so check renderer and exporter support.
- glTF behaviour: `KHR_interactivity` is ratified (28 August 2026) for embedded behaviour graphs; `KHR_animation_pointer` is ratified for animating arbitrary properties. Check engine support before depending on either.
- WebXR: the WebXR Device API is a W3C Candidate Recommendation Draft (4 December 2026). visionOS Safari supports immersive WebXR without immersive AR.

These formats are complementary, not interchangeable. `3D Tiles 1.1` remains the approved OGC Community Standard; 3D Tiles 2.0 is a proposed work item (public comment opened July 2026), not an adopted standard.""")

insert_before("# 17. Accessibility, resilience, and usability", """## 16.7 Measure against current thresholds

Platform facts checked on 23 December 2026 (sources in `references/platform-state-2026.md`):

- Core Web Vitals, good at the 75th percentile on mobile and desktop: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. No threshold change was announced for 2026.
- Lighthouse guidance: aim for total page transfer under 1,600 KiB and treat 5,000 KiB as a red flag. A 3D page gets no special allowance; defer the renderer and model and show a poster or fallback first.
- Khronos 3D Commerce targets for one product model: at most 3 MB, 150,000 triangles for mobile AR/catalogue, 250,000 triangles for desktop view, and under 20 draw calls for the mobile target.
- Use KTX2/Basis textures for the 3D renderer where supported; use AVIF or WebP for page images and posters.
- Rough Gaussian splat budgets from Spark: 1–2 million on Android, 1–3 million on iPhone, 1–5 million on computers. These are starting points; profile the real scene.

""")

insert_before("# 18. Security, data integrity, and maintainability", """## 17.7 Accessibility conformance targets (December 2026)

- WCAG 2.2 (W3C Recommendation, 12 December 2024) is the current conformance target. WCAG 3.0 is still a Working Draft (10 September 2026).
- The European Accessibility Act (Directive (EU) 2019/882) applies from 28 June 2025 to covered consumer services, for example e-commerce, consumer banking, electronic communications, access to audiovisual media services, and specified passenger-transport services. It is not a blanket rule for every website; microenterprises providing services and some other cases are excluded.
- The Directive asks for services that are perceivable, operable, understandable, and robust. EN 301 549 v3.2.1 is the harmonised standard listed by the European Commission (23 November 2026). Version 4.1.1 (published September 2026) adopts WCAG 2.2 but is not yet cited as harmonised.
- National law and enforcement differ. State the conformance target you tested against in the delivery note. This skill gives engineering guidance, not legal advice.

""")

insert_before("## Research and design\n", """## Platform and standards status (checked 23 December 2026)
- Three.js releases and migration guide: https://github.com/mrdoob/three.js/releases
- Three.js WebGPURenderer manual: https://threejs.org/manual/pages/webgpurenderer
- React Three Fiber releases: https://github.com/pmndrs/react-three-fiber/releases
- WebGPU implementation status: https://github.com/gpuweb/gpuweb/wiki/Implementation-Status
- Khronos glTF extension registry: https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md
- OGC 3D Tiles: https://www.ogc.org/standards/3dtiles
- W3C WebXR Device API: https://www.w3.org/TR/webxr/
- Spark Gaussian splats documentation: https://sparkjs.dev/docs/overview
- Web Vitals: https://web.dev/articles/vitals
- Khronos 3D Commerce publishing targets: https://github.com/KhronosGroup/3DC-Asset-Creation/blob/main/asset-creation-guidelines-1.0/full-version/sec99_PublishingTargets/PublishingTargets.md
- Directive (EU) 2019/882 (European Accessibility Act): https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
- GSAP Standard license: https://gsap.com/standard-license

""")

rep("Version 2.1 extends v2.0 with research sections 150–207", "Version 2.2 adds checked platform facts (23 December 2026) and does not change the v2.1 research content. Version 2.1 extends v2.0 with research sections 150–207")

out = out_dir / "SKILL.md"
out.write_text(s, encoding="utf-8", newline="\n")
print("v2.2 SKILL.md chars:", len(s), "lines:", s.count("\n") + 1)
