# Professional 3D Website Skill — research, audit, v2.1, and benchmark

This repository holds a separate piece of work from the earlier `website-skill-benchmark` project. It audits a supplied 3D website skill against its own research, rebuilds the skill as v2.1, and uses v2.1 to build and test one new 3D website.

## Contents

| Path | What it is |
|---|---|
| `_skill-v2.0/` | The supplied skill, unchanged (`SKILL.md` 86,431 bytes, `README.md`). |
| `_skill-v2.1/` | Rebuilt skill: `SKILL.md` plus four on-demand reference files, `README.md`, `CHANGELOG.md`. |
| `research/Research 3D Website Skill.md` | The supplied research transcript, unchanged (1,066,540 characters, 55 messages, sections 1–222). |
| `reports/research-reading-notes.md` | Reading notes for the whole research file (13 blocks). |
| `reports/skill-audit.md` | Audit: what v2.0 carries from the research, what it misses, what v2.1 changes, checks and limits. |
| `reports/v2.1-benchmark.md` | How v2.1 was applied to the benchmark site, the QA evidence, and the result. |
| `reports/qa-tide-clock.json` | Raw browser check results for the benchmark site. |
| `sites/tide-clock/` | Benchmark site: Orrin Tidal Instruments, a fictional tide-clock studio. |
| `screenshots/tide-clock/` | Desktop, mobile, reduced-motion, and no-JavaScript screenshots. |
| `tools/` | Validation, coverage probe, reproducible v2.1 build, and browser capture scripts. |

## Headline results

- The supplied v2.0 skill implements research up to about section 149 and sections 208–222 (environment chapter), but leaves out most of sections 150–207: interaction systems and editors, persistence, narrative storytelling, creative exploration, composition, typography, generative visual systems, brand identity systems, motion identity, and dynamic identity testing.
- Evidence: `tools/check_coverage.py` probes 50 topics with 218 terms. v2.0 finds 91. v2.1 (SKILL.md + references) finds 200. The 18 left are synonyms or wording differences, not missing topics.
- v2.1 keeps the v2.0 text, adds new subsections to chapters 3, 4, 5, 13, 14, 19, 20, 21, and 22, and moves detail into four reference files that are loaded only when a project needs them.
- v2.1 was then used to build `sites/tide-clock/`: procedural Three.js geometry, a printed canvas dial, three selectable parts, an exploded view, a working gear-train view, a three-finish configurator saved to `localStorage`, a chapter-based camera, keyboard control, reduced-motion and no-WebGL/no-JavaScript fallbacks.

## Run the benchmark site

```bash
python -m http.server 8137 --directory sites/tide-clock
# open http://127.0.0.1:8137/
```

The site uses no build step. Three.js r170 is vendored at `sites/tide-clock/vendor/three.module.js` with its MIT licence (`THREE-LICENSE.txt`); there are no other dependencies and no network requests.

Controls: scroll to move between chapters; drag the instrument to tilt it; click a part in the 3D view or use the part buttons (keyboard accessible); use "Show the parts apart"; run or pause the movement and change its speed; choose a finish. Append `?qa=1` for the deterministic capture mode (pixel ratio 1, instant transitions).

## Run the tools

```bash
python tools/validate_skill.py _skill-v2.0
python tools/validate_skill.py _skill-v2.1
python tools/check_coverage.py _skill-v2.0
python tools/check_coverage.py _skill-v2.1
python tools/patch_v21.py          # rebuild _skill-v2.1/SKILL.md from the v2.0 snapshot
python tools/capture_tide_clock.py # screenshots + reports/qa-tide-clock.json (Playwright Chromium)
```

## Honest limits

- Orrin Tidal Instruments and the Haldon tide clock are invented for this study. No real business, product, measurement, or quote is claimed. The tide-hand ratio (one turn per 12 h 25 min) is the only real-world fact used, and the site says its motion is illustrative.
- All browser checks ran in headless Chromium with software WebGL (SwiftShader) on this machine. No physical phone, Safari, Firefox, or real GPU was tested.
- The coverage probe is a keyword check, not a semantic proof. See `reports/skill-audit.md`.
- Screenshots taken under software WebGL can differ slightly in shading from a hardware GPU.
