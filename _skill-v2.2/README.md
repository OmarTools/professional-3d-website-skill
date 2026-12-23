# Professional 3D Website Builder — skill v2.2

A provider-neutral AI skill for planning, art-directing, designing, engineering, and validating distinctive websites and interactive 3D experiences. v2.2 keeps the v2.1 research content and adds platform and standards facts checked against official sources on 23 December 2026.

## Contents

- `SKILL.md` — core skill: 23 chapters, workflow, quality gates, reference library (1,801 lines).
- `references/creative-direction.md` — load when choosing a concept, reviewing composition, typography, or a finished page.
- `references/interaction-systems.md` — load for configurators, planners, editors, node graphs, persistence, and the browser test loop.
- `references/brand-systems.md` — load for existing brands, flexible and motion identities, and identity QA.
- `references/generative-systems.md` — load for generative graphics, variable/kinetic typography, SVG illustration, and rule-driven layouts.
- `references/platform-state-2026.md` — load when you pick a renderer, format, splat pipeline, performance budget, or accessibility target; every fact is dated and linked, with a "how to re-check" table.
- `CHANGELOG.md` — what changed from v2.1 and why.

## What is new in v2.2

- Three.js r188 status, `WebGPURenderer` experimental label, `WebGLRenderer` still recommended, WebGL 1 removed in r163.
- React Three Fiber v9 stable, v10 beta with WebGPURenderer default.
- WebGPU shipping versions for Chrome, Edge, Safari 26, and Firefox 141–147; remaining gaps.
- Gaussian splat rendering (Spark, CesiumJS, PlayCanvas/SuperSplat), compression (SOG, SPZ), and rough device budgets.
- AI-generated 3D asset gates: scale, rigging limits, license and input-rights checks; glTF extensions and 3D Tiles status; WebXR status.
- Core Web Vitals thresholds and delivery budgets (Lighthouse, Khronos 3D Commerce); GSAP license status; Rapier version.
- WCAG 2.2, WCAG 3.0 draft, European Accessibility Act scope, and EN 301 549 versions.

## How to use

1. Give the AI `SKILL.md` together with the `references/` folder.
2. Invoke the skill for a website, interactive 3D experience, product viewer, configurator, architectural visualization, or spatial information application.
3. Add the companion skill `_skill-web-3d-qa/` when the page is built, to run a repeatable browser check.
4. Let the skill classify the project, test the creative concept, plan the architecture, build a vertical slice, test it in a browser, and report what was and was not verified.

## Validation

From the repository root: `python tools/validate_skill.py _skill-v2.2`.

Companion skill: `_skill-web-3d-qa/` (headless browser QA with `scripts/qa_check.py`).
