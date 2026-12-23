# Changelog

## 2.2 — 2026-12-23

Adds current platform and standards facts, checked against official sources on 23 December 2026, and closes gaps found when building the tide-clock benchmark (versions, budgets, splats, AI-asset rights, accessibility law).

### SKILL.md

- Version line names the check date and points to `references/platform-state-2026.md`.
- Reference table lists the new file; the count of reference files is no longer hard-coded.
- 6.1 rendering table: adds Gaussian-splat capture projects with a splat-capable renderer row.
- 6.2: Three.js r188 / `WebGPURenderer` experimental status / `WebGLRenderer` still recommended / WebGL 1 removed in r163; WebGPU shipping versions for Chrome, Edge, Safari, Firefox; R3F v9 stable and v10 beta.
- 6.3: GSAP free under its Standard license since 3.13 (April 2025), with the competing-builder restriction; Motion, Anime.js, Rive listed as alternatives.
- 10.1: record tool and model version, prompt or capture source, and license for every generated or captured asset.
- New 10.2a: gates for AI-generated models and Gaussian splats (file checks, scale, rigging limits, splat formats and budgets, license and input-rights caveats with the Hunyuan3D 2.1 example).
- 12.2: ratified glTF extensions (`KHR_gaussian_splatting`, `KHR_interactivity` 28 Aug 2026, `KHR_animation_pointer`), draft compression proposals, WebXR status and visionOS limits, and the 3D Tiles status (1.1 approved; 2.0 only a proposed work item).
- New 16.7: Core Web Vitals thresholds, Lighthouse transfer guidance, Khronos 3D Commerce model targets, texture formats, Spark splat budgets.
- New 17.7: WCAG 2.2 and WCAG 3.0 status, European Accessibility Act scope and exclusions, EN 301 549 versions (v3.2.1 harmonised; v4.1.1 not yet cited), national-law caveat.
- Reference library: new "Platform and standards status (checked 23 December 2026)" list with official links.

### New reference file

- `references/platform-state-2026.md` — dated facts with source links for renderers, WebGPU, formats, splats, AI 3D tools, animation libraries, physics, budgets, accessibility, and a "how to re-check" table.

### Unchanged

- v2.1 research content, the four v2.1 reference files, `_skill-v2.0/`, and `_skill-v2.1/`.

## 2.1 — 2026-12-22

See `_skill-v2.1/CHANGELOG.md`.
