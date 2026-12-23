---
name: web-3d-qa
description: Companion to the Professional 3D Website Builder skill. Gives the AI a repeatable headless-browser check for any web page or 3D site (console errors, failed requests, canvas actually drawing, missing labels, heading order, contrast, keyboard focus, tap targets, overflow, reduced motion, no-JavaScript text, lab LCP/CLS and transfer size), and explains how to triage the results without overclaiming what they prove.
---

# Web 3D QA — evidence before claims

## 1. Purpose and scope

Use this skill after a page or 3D experience is built, and before you tell anyone that it "works". It runs one deterministic browser pass, saves the raw results, and turns them into a short list of pass, fail, and warn items.

It fits the "browser testing" and "what was and was not verified" sections of the Professional 3D Website Builder skill. It does not replace that skill and it does not judge visual quality.

Use it for:
- Any local or public URL you are allowed to load.
- A quick regression check after a change to layout, CSS, or the 3D bootstrap code.

Do not use it to:
- Test flows that need a login or real user data.
- Claim conformance (WCAG, EAA, or similar). Automated checks find only a subset of problems.
- Measure real-world performance. The numbers are lab numbers from one headless run.

## 2. What the script checks

Script: `scripts/qa_check.py` (Python 3 + Playwright with Chromium).

| Check id | What it observes | What it does not prove |
|---|---|---|
| `console` | Console errors, page errors, warnings during load and scroll of the desktop view | Bugs that only appear after complex interaction |
| `requests` | Failed network requests and HTTP status | Server behavior under load |
| `document` | `lang`, title, meta description, one `h1`, heading order, duplicate ids, skip link | Wording quality |
| `labels` | Images without `alt`; buttons and links without an accessible name; form fields without a label | Whether the accessible name makes sense |
| `contrast` | Contrast ratio of sampled text against the first opaque ancestor background (WCAG AA thresholds: 4.5:1 normal, 3:1 large) | Text over images, gradients, or canvas; hover and focus states |
| `keyboard` | First ten Tab stops, and whether each focused element shows an outline or shadow | Whether the focus order is logical, or whether every widget is operable |
| `canvas` | Canvas element has a real size and its screenshot is not a single flat colour (WebGL is drawing). Retries up to 6 times, 0.9 s apart, so a slow first frame on software WebGL is not called flat; records `attempts` | Whether the drawing is correct, the right model, or smooth |
| `overflow` | Horizontal overflow at desktop (1440×900) and mobile (390×844) | Broken layout inside a scroll container |
| `vitals` | Lab LCP, lab CLS, DOMContentLoaded and load time, request count, transfer bytes | Field data (INP, real-device Core Web Vitals) |
| `tap_targets` | Visible links, buttons, and fields smaller than 24×24 CSS px on mobile (WCAG 2.2 SC 2.5.8), with inline sentence links skipped | Whether the spacing exception applies |
| `reduced_motion` | Page loads without errors with `prefers-reduced-motion: reduce`; lists running animations at capture time | That every moving part actually stops |
| `no_javascript` | With JavaScript off: `h1` text still renders, readable word count, `noscript` text | That every control still works (it cannot) |

Each check returns a status: `pass`, `fail`, `warn`, or `info`. Exit code is 0 when there is no `fail`, 2 otherwise.

## 3. How to run

From the repository root:

```
python tools/qa_check.py --url http://127.0.0.1:8137/ --out reports/qa-example.json --shots screenshots/example
```

Options:
- `--url` page to test (required). For local sites, start a static server on `127.0.0.1` first, for example `python -m http.server 8137 --bind 127.0.0.1 --directory sites/tide-clock`.
- `--out` path for the JSON result (default: `qa-result.json`).
- `--shots` folder for `desktop.png` and `mobile.png` (optional).
- `--wait` extra milliseconds to wait after load for the 3D scene and fonts (default 1200).
- `--max-contrast` maximum listed contrast problems (default 20).

The script uses software WebGL flags (`--use-angle=swiftshader`) so it runs on machines without a GPU. That is slow and is not a performance test.

If the page has a test or QA mode that disables animation or auto-scroll, use it for stable screenshots, and run one pass without it for the console and network checks.

## 4. Reading the results

Triage in this order:

1. **`fail` on `console`, `requests`, or `canvas`** — the page is broken or the 3D view never drew. Fix first. A flat canvas colour can mean: renderer not started, camera inside geometry, zero-size canvas, or the canvas is hidden behind a fallback element. Check CSS that overrides the `hidden` attribute.
2. **`fail` on `document` or `labels`** — cheap to fix and usually real. A missing accessible name on a canvas or icon button is common in 3D pages.
3. **`fail` on `overflow`** — find the element with the widest bounding box; 3D pages often break here because a canvas or absolutely positioned stage is wider than the viewport.
4. **`fail` on `contrast`** — check the pairs listed. Treat `bgImage: true` entries as "measure by hand". Small fine print below 12 px fails often; raise contrast or size.
5. **`fail` on `vitals` (CLS > 0.1 or LCP > 2500 ms)** — real if the page is small, but remember this is one headless software-GL run. Compare two runs before optimizing. Large transfer size on a 3D page is usually the renderer bundle or an uncompressed model.
6. **`warn` on `tap_targets`** — look at the elements. WCAG allows an exception when circles of 24 px around targets do not overlap.
7. **`reduced_motion` and `no_javascript`** — open the screenshots and look. A clean load does not mean motion stopped or that cover text is not blocking the page without JavaScript.

Common 3D faults this catches, with typical causes:
- `canvas` flat or `fail`: fallback element not hidden; renderer sized from `window` instead of the canvas; script error before first frame.
- `console` error: import path wrong; WebGL context creation failed without a fallback path; missing texture file.
- `labels`: `<canvas>` without a name; buttons that contain only an icon; a range input with a visual label but no `for`.
- `overflow` on mobile: fixed-width stage, `100vw` plus scrollbar, or long unbroken strings.

## 5. Manual checks the script cannot do

Always list these as not verified unless you did them:
- A real GPU, a real phone, Safari, and Firefox.
- A screen reader (VoiceOver, NVDA, TalkBack) and real keyboard operation of the 3D canvas itself (picking, dragging).
- Real interaction flows: tools toggling, state saved after reload, error states.
- Visual composition and art direction. Look at the desktop and mobile screenshots and at the live page.
- Field performance (real INP, CrUX data) and frame rate.
- Legal conformance (WCAG, European Accessibility Act). Say which target you checked and that it was a partial check.

## 6. Reporting rule

State what the script observed, in the past tense, with numbers from the JSON file. Never write "fully accessible", "works on all browsers", or "performant" from this script alone. A passing run means: at this viewport, in headless Chromium with software WebGL, these specific checks found no failure.

## 7. Files

- `SKILL.md` — this guide.
- `scripts/qa_check.py` — the check script. Copy it into the `tools/` folder of the project that uses it.
