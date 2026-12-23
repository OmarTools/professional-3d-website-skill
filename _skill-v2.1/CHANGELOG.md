# Changelog

## 2.1 — 2026-12-22

Adds the research that the v2.0 package did not carry into the skill. v2.0 was built from the v1 draft plus the environment chapter (research sections 208–222); sections 150–207 were never integrated. Measured with `tools/check_coverage.py` (218 probe terms over 50 topics): v2.0 matched 91, v2.1 matches 200. The 18 unmatched probes are synonyms or wording differences (for example "scrollytelling", "axe-core", "nielsen", "feature node"), not missing topics.

### SKILL.md

- Frontmatter description extended to cover identity systems, composition and typography, generative visual systems, interaction models, and validation.
- Added "How to use the reference files" and four on-demand reference files under `references/`.
- New 3.5 Test concepts before committing; 3.6 Record creative decisions.
- New 4.4 Choose a navigation model from the content; 4.5 Use narrative states and progressive disclosure.
- New 5.5 Brand and identity systems; 5.6 Generative identity, typography, and SVG graphics.
- New 13.10 Separate the document model from the scene; 13.11 Make tools and modes explicit; 13.12 Persistence and versioned documents; 13.13 Node and graph editors.
- Workflow: Phase 2 adds identity assessment, outside-category references, metaphor test, brand specification; Phase 7 adds behaviour journeys, deterministic screenshot states, and manual accessibility checks.
- Acceptance checklist: new groups for identity/composition/meaning and interaction systems/editors.
- New 21.7 Work as a production partner.
- Reference library: new "Creative, identity, and interaction references" list.

### New reference files

- `references/creative-direction.md` — originality and intention tests, visual metaphor, controlled exploration, Pareto selection, composition and visual psychology, attention and affordance, typography, review system, evidence-based critique, reference analysis.
- `references/interaction-systems.md` — interaction system types, document model and commands, modes and state machines, constraints, graphs, pointer handling, editor foundations, persistence, node editors, production loop and browser testing.
- `references/brand-systems.md` — identity assignment, fixed/flexed/free, adaptive logos, motion identity, executable brand system, variation testing, anti-patterns.
- `references/generative-systems.md` — seeded variation, procedural typography and variable fonts, SVG engine, layouts, procedural illustration, 3D typography, real-time graphics, responsive generation, export.

### Tools

- `tools/validate_skill.py` — frontmatter, chapter numbering, reference links, placeholder and size checks.
- `tools/check_coverage.py` — research-topic coverage probe (evidence for this changelog).
- `tools/patch_v21.py` — reproducible build of v2.1 SKILL.md from the v2.0 snapshot.

## 2.0 — supplied package

Single `SKILL.md` (86,431 bytes, 1,577 lines) plus README, built from the v1 draft with the environment chapter (11.5–11.17) inserted. No scripts, no reference files, no changelog.
