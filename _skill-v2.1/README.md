# Professional 3D Website Builder — skill v2.1

A provider-neutral AI skill for planning, art-directing, designing, engineering, and validating distinctive websites and interactive 3D experiences. It is a continuation of the supplied v2.0 package (kept unchanged in `_skill-v2.0/`).

## Contents

- `SKILL.md` — core skill: 23 chapters, workflow, quality gates, reference library.
- `references/creative-direction.md` — load when choosing a concept, reviewing composition, typography, or a finished page.
- `references/interaction-systems.md` — load for configurators, planners, editors, node graphs, persistence, and the browser test loop.
- `references/brand-systems.md` — load for existing brands, flexible and motion identities, and identity QA.
- `references/generative-systems.md` — load for generative graphics, variable/kinetic typography, SVG illustration, and rule-driven layouts.
- `CHANGELOG.md` — what changed from v2.0 and why.

## How to use

1. Give the AI `SKILL.md` (for example as `SKILL.md` in a skill folder) together with the `references/` folder.
2. Invoke the skill for a website, interactive 3D experience, product viewer, configurator, architectural visualization, or spatial information application.
3. Let the skill classify the project, test the creative concept, plan the architecture, build a vertical slice, test it in a browser, and report what was and was not verified.

The skill is provider-neutral. Verify package versions, browser support, and current API documentation before implementation.

## Validation

Run `python tools/validate_skill.py _skill-v2.1` from the repository root to check frontmatter, chapter numbering, and reference links.
