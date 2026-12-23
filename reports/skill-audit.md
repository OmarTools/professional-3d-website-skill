# Audit — research, supplied v2.0 skill, and the v2.1 rebuild

Date: 2026-12-22

## 1. Sources

| Item | Supplied location | Copy in this repository |
|---|---|---|
| Skill v2.0 | `C:\Users\aottw\Downloads\professional-3d-website-skill-v2\professional-3d-website-skill\` (`SKILL.md`, `README.md`) | `_skill-v2.0/` (unchanged) |
| Research transcript | `C:\Users\aottw\Downloads\Research 3D Website Skill.md` | `research/Research 3D Website Skill.md` (unchanged) |

Research file: 1,066,540 characters, 27,013 lines, 55 ChatGPT messages. It holds numbered research sections 1–222, the build log of a first skill (v1.0), more research, and the final build of v2.0.

Skill v2.0: `SKILL.md` 86,431 bytes, 1,577 lines, 86,237 characters, 12,032 words, 23 chapters, 165 numbered headings; `README.md` 2,096 bytes. No scripts, no reference files, no changelog.

## 2. How the research was read

1. A temporary copy with the export's UI tags stripped (956,585 characters, 26,616 lines) was split into 22 parts of about 44,000 characters.
2. Parts 01–13 were read in order. The tail of part 13 starts the v1.0 skill build: a shell transcript that writes a 52,433-character `SKILL.md`.
3. That v1.0 block was compared programmatically with the shipped v2.0 `SKILL.md`:
   - v1.0 has 750 non-blank lines; 749 appear verbatim in v2.0 (the only exception is the shell `EOF` marker).
   - Every numbered heading in v1.0 exists in v2.0. The only numbered headings absent from v1.0 are 11.5–11.17 (procedural environments).
   - So v2.0 = v1.0 text + the environment chapter + its checklist items and references. v1.0 adds no unique content, and it was read in full inside v2.0.
4. Parts 14–22 were then read in order: the rest of the v1.0 build, research sections 150–222, and the v2.0 build log. Notes for every range are in `reports/research-reading-notes.md` (13 blocks, about 100 KB).

The last message in the export is only a summary card with download links; the skill text itself is the `SKILL.md` file.

## 3. What v2.0 carries from the research

Research through about section 149 is well represented (project classification, design systems, tech selection, 3D architecture, camera, lighting, procedural environments, BIM/GIS/digital twins, animation/physics, performance, accessibility, security, workflow, quality gates). Sections 208–222 were added in v2.0 as chapter 11.5–11.17.

Sections 150–207 are largely absent. Evidence: `tools/check_coverage.py` probes 50 topics with 218 terms drawn from sections 123–222.

| Variant | Probe terms found |
|---|---|
| `_skill-v2.0` | 91 / 218 |
| `_skill-v2.1` (SKILL.md + references) | 200 / 218 |

Topics missing or nearly missing in v2.0 (found terms / probes):

| Research | Topic | v2.0 |
|---|---|---|
| 150–152 | Document model, commands, tool state machines, pointer capture, multi-select, autosave, schema versions, collaboration | 0–1 of 3–5 each |
| 153–157 | Navigation models, narrative states, node/graph editors, decision gates, behaviour test plans | 0–2 |
| 162–169 | Meaningful novelty, visual metaphor, design genome, shape grammar, Pareto selection, hard vs soft constraints, defect classification, iteration log, rejection checklist | 0 at all topics except 1 |
| 172–178 | Gestalt, figure-ground, asymmetry/visual weight, eye-tracking stages, variable fonts, RTL testing, grayscale/silhouette/thumbnail review, visual rhythm | 0–3 |
| 181–195 | Seeded variation, controlled distributions, procedural typography, variable-font axes, SVG filters/textPath, layout grammars, subgrid, container queries, flow fields, 3D text methods, complexity tiers, SVG export hygiene | 0–2 |
| 196–207 | Fixed/flexed/free identity, responsive logo family, motion identity and tokens, five brand layers, executable brand specification, design-system compiler, studio case lessons, reference reverse-engineering, dynamic identity QA, brand maturity | 0–1 |
| 135–144 | Retargeting, root motion, Verlet, crossfade detail | 4 of 7 terms |

The 18 probes still unfound in v2.1 are synonyms or wording differences (for example "scrollytelling", "axe-core", "nielsen", "feature node", "genotype"), not missing topics.

## 4. Packaging observations on v2.0

- One 86 KB `SKILL.md` (about 12,000 words) in a single file. Common skill practice keeps `SKILL.md` short and moves detail into on-demand reference files; long single files consume context even when most of the detail is irrelevant to the current project.
- No `references/`, no validation script, no `CHANGELOG.md`, no version note inside the file.
- `README.md` describes a "provider-neutral reusable AI skill" and lists coverage that matches the file; it does not mention the missing research.
- Frontmatter is valid (`name`, `description`); `description` was current but did not mention identity systems, generative graphics, configurators, or editors.

## 5. v2.1 — what changed

v2.0 is kept unchanged in `_skill-v2.0/`. v2.1 lives in `_skill-v2.1/` and is built reproducibly by `tools/patch_v21.py` from the v2.0 `SKILL.md`.

| File | Size | Purpose |
|---|---|---|
| `SKILL.md` | 104,760 bytes, 1,746 lines | Core skill; v2.0 chapters kept, new guidance added as subsections |
| `references/creative-direction.md` | 11,225 bytes, 83 lines | Sections 153–154, 162–179, 200–201 |
| `references/interaction-systems.md` | 8,699 bytes, 95 lines | Sections 150–157 |
| `references/brand-systems.md` | 8,253 bytes, 90 lines | Sections 196–206 |
| `references/generative-systems.md` | 11,158 bytes, 80 lines | Sections 181–195 |
| `CHANGELOG.md` | — | Changes from v2.0 and coverage numbers |
| `README.md` | — | Install and use |

Additions to `SKILL.md`:

- "How to use the reference files" table (load only what the project needs).
- 3.5 Test concepts before committing; 3.6 Record creative decisions.
- 4.4 Navigation models; 4.5 Narrative states and progressive disclosure.
- 5.5 Brand and identity systems; 5.6 Generative identity, typography, and SVG graphics.
- 13.10 Document model and commands; 13.11 Tool modes and state machines; 13.12 Persistence and versioned documents; 13.13 Node and graph editors.
- 14.9 Retargeting, root motion, and constraint animation.
- Workflow Phase 2 (identity assignment, outside-category references, metaphor test, brand specification) and Phase 7 (behaviour journeys, deterministic screenshot states, manual accessibility checks).
- Acceptance checklist groups for identity/composition/meaning and interaction systems/editors.
- 21.7 Work as a production partner.
- New reference list for creative, identity, and interaction sources.

## 6. Checks run

- `python tools/validate_skill.py _skill-v2.0` → PASS (frontmatter, sequential chapters 1–23, no placeholders).
- `python tools/validate_skill.py _skill-v2.1` → PASS; all four references are linked from `SKILL.md`.
- `python tools/check_coverage.py _skill-v2.0` → 91/218; `_skill-v2.1` → 200/218.

## 7. Limits of this audit

- The coverage probe is a keyword check, not a semantic proof. A found term can still be shallowly treated; a missing term can be covered by a synonym. The four reference files were written from the reading notes, not copied from the research.
- The research's cited sources (papers, product documentation, statistics) were not independently verified here. v2.1 repeats them as research claims with the same caveats as the original ("verify current versions and official documentation").
- v2.1 keeps v2.0's existing chapter numbering and structure; it does not renumber chapters 19–23.
