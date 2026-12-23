"""Build _skill-v2.1/SKILL.md from _skill-v2.0/SKILL.md with targeted insertions."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "_skill-v2.0" / "SKILL.md").read_text(encoding="utf-8")
s = src

def insert_before(anchor, block, count=1):
    global s
    assert s.count(anchor) >= 1, f"anchor not found: {anchor!r}"
    s = s.replace(anchor, block + anchor, count)

# 1. Frontmatter description
old_desc = "Prioritizes original human-quality design, functional interactions, responsive performance, accessibility, and production-ready implementation over generic AI-generated layouts."
new_desc = old_desc + " Covers brand and identity systems, composition and typography, generative visual systems, configurator and editor interaction models, procedural environments, and browser-based validation."
assert old_desc in s
s = s.replace(old_desc, new_desc, 1)

# 2. Version line and how to use the reference files
old_head = "# Professional 3D Website Builder\n\n## Mission"
new_head = """# Professional 3D Website Builder

Version 2.1. Reference files live in `references/` next to this file.

## How to use the reference files

Read the four reference files when the project needs them. Do not load all of them by default.

| File | Load when |
|---|---|
| `references/creative-direction.md` | Choosing a concept, writing a metaphor, reviewing composition, typography, or a finished page |
| `references/interaction-systems.md` | Building a configurator, planner, editor, node graph, saved project, or browser test loop |
| `references/brand-systems.md` | The project has an existing brand, needs a flexible identity, motion identity, or identity QA |
| `references/generative-systems.md` | The project needs generative graphics, variable or kinetic typography, SVG illustration, or rule-driven layouts |

## Mission"""
assert old_head in s
s = s.replace(old_head, new_head, 1)

# 3. Sections 3.5 and 3.6 before chapter 4
insert_before("# 4. Information architecture and content", """## 3.5 Test concepts before committing

Apply these checks before implementation. Details are in `references/creative-direction.md`.

- **Creative-intention test:** state what the design communicates, why this form and this behaviour were chosen, and how the visitor receives the meaning.
- **Metaphor rejection test:** relates to the subject; clarifies information; supports the whole site; suggests original interactions; has depth beyond colour; recognisable without explanation; works on mobile; creates a recognisable identity.
- **Hard constraints vs soft preferences:** working CTA, mobile support, accessible content, valid configuration, and accurate dimensions are never traded for visual novelty. Expressiveness, decoration, and cinematic pacing can be.
- **Pareto selection:** drop candidates that are worse on every criterion; compare the trade-offs of the rest against the project priorities. Do not collapse everything into one score.
- **Reject generic work:** if the design could belong to almost any business, the metaphor explains nothing, effects hide weak composition, 3D is irrelevant, or the page works only in one screenshot, fix the underlying decision.
- **Learn principles, not screenshots:** analyse a reference in seven layers (concept, identity, composition, content, interaction, motion, technology), record what not to copy, and compare three to five unrelated references.

## 3.6 Record creative decisions

Keep a short log while the work is long. For each important decision record: decision, reason, consequences, rejected alternatives. For each visual review record: problem, hypothesis, change, viewport and state tested, result, kept or reverted. Preserve known-good versions and one alternative branch when experimenting. Stop when critical function works, content is complete, main defects are resolved, interactions and responsive layouts are tested, accessibility is addressed, performance is acceptable, and further changes give diminishing returns.

""")

# 4. Navigation and narrative in chapter 4
insert_before("# 5. Design systems for 2D and 3D", """## 4.4 Choose a navigation model from the content

Navigation is part of the creative concept, not a fixed top bar. Choose from the content structure:

| Model | How it works | Suitable project |
|---|---|---|
| Editorial | Conventional sections and articles | Professional brands |
| Spatial | Explore locations in an environment | Architecture, exhibitions |
| Object-based | Select objects to discover content | Product presentations |
| Narrative | Progress through a guided sequence | Storytelling, campaigns |
| Timeline | Explore points in time | History, processes |
| Graph | Explore relationships between entities | Knowledge systems, technical products |
| Map | Select geographic areas | Real estate, tourism, infrastructure |
| Hybrid | Combined spatial and editorial access | Complex experiences |

- Object-based navigation always needs a conventional alternative (product index or menu); never rely on invisible hotspots.
- Spatial navigation offers guided exploration for first-time visitors and free exploration with a map, room selection, and overview control.
- Always communicate location: current chapter or area, mini-map or floor indicator, breadcrumb, compass or north indicator, visible destination markers, return-to-overview.
- Navigation may express identity (section lines, node maps, numbered destinations, technical diagrams) but never at the cost of understanding.

## 4.5 Use narrative states and progressive disclosure

For stories, explainers, and scroll-driven experiences:

- Useful sequence: establish the subject → central question → essential structure → relationships → transformation or consequence → investigation → summary.
- Three patterns: guided (prepared order), exploratory (visitor chooses), hybrid (guided route plus free investigation; often strongest).
- Define narrative states explicitly. Each state specifies camera position, selected object, visible components, labels, explanatory content, animation progress, highlighted data, and optional sound. States make the experience reproducible and testable.
- Transitions must explain relationships: a shell opens to reveal structure, a product explodes into components, a region becomes a site, a machine turns transparent, a diagram becomes its 3D form.
- Preserve reader control: scrolling or a next control advances the story, but visitors can jump to sections, read before advancing, and skip animation. No long forced sequences, no animation gates.
- Progressive disclosure levels: overview → structure → relationships → technical detail → investigation.

""")

# 5. Brand and generative identity in chapter 5
insert_before("# 6. Selecting and structuring the technology", """## 5.5 Brand and identity systems

Details are in `references/brand-systems.md`.

- First decide the assignment: apply an existing identity; extend it for digital; build a flexible system; create a new identity; or design a project-specific art direction alongside the brand. Never replace a recognisable logo because a new one looks attractive.
- Use the fixed / flexed / free model. **Fixed** (logo, wordmark, primary colours, typefaces, proportions, clear space) preserves recognition. **Flexed** (secondary palette, patterns, illustrations, grids, section compositions) varies inside rules. **Free** (campaigns, experimental presentations) follows principles. Define fixed elements first; too much flexibility fragments the identity.
- Responsive logo family: primary, compact, stacked, symbol, monogram — designed variants selected by available space (container queries preferred), tested at rendered size.
- Motion identity: define timing, acceleration, deceleration, weight, elasticity, directionality, rhythm, continuity, and spatial behaviour; express them as motion tokens and a behaviour library (logo, typography, geometry, navigation, environment) with initial state, final state, and interruption. Brand animation is not interface feedback. Reduced motion keeps identity (morph → crossfade, sweep → appearance, final static mark).
- Make the identity executable: write tokens and rules (colour roles, type roles, approved combinations, clear space, minimum sizes, layout grammars, prohibited combinations) into structured files (`brand-system/foundations`, `identity`, `motion`, `spatial`, `components`, `applications`). Tokens give consistency; rules give judgement. Global rules must not force one layout for every page.
- Test the variation space: default, maximum variation, minimum detail, dense content, long text, mobile, reduced motion, several seeds. Invariants: recognisable logo geometry, consistent type roles, valid colour relationships, sufficient contrast, primary motif present, approved motion. Keep the identity consistent; let the presentation adapt.

## 5.6 Generative identity, typography, and SVG graphics

Details are in `references/generative-systems.md`. Use these techniques only when rule-based variation strengthens the identity.

- Separate a fixed identity layer (palette, type, geometry, proportions, spacing) from a generative variation layer (position, density, rotation, scale, repetition, direction, motion). Describe it as a grammar with constraints.
- Seed every generated decision. Keep the approved seed in the final configuration so backgrounds, compositions, and screenshots reproduce exactly.
- Control variation: primary and secondary groups, a planned distribution (for example 70% small, 20% medium, 10% large shapes), a few emphasised elements, repeated structure. Uniform random properties produce noise, not design.
- Procedural typography: parametric (axes), layout generation, kinetic, geometric transformation, spatial. Use variable font axes (`wght`, `wdth`, `opsz`, custom) only when the file supports them; prefer high-level CSS properties; recheck line wrapping when axes change; animate words, not whole blocks; keep one semantic text node.
- SVG: paths, `textPath`, masks, and filters (`feTurbulence`, `feDisplacementMap`, `feGaussianBlur`) as a small coherent design language. Keep the readable text separate from the distorted copy. Use localised filters, sensible `viewBox`, unique IDs, and no unused definitions. Do not convert all text to paths.
- Layouts: use a grid with content-aware grammar (short statement, long text, product visual, 3D interaction area, comparison, data, collection, process), CSS Grid with `subgrid`, and container queries for reusable sections. Generate a different composition for mobile when scaling would fail.
- Pick the simplest renderer: SVG, Canvas 2D, HTML/CSS, SDF text, Three.js, shader, or pre-rendered image. Validate the specification before rendering, and keep the specification, seed, and renderer with the output.

""")

# 6. Interaction systems in chapter 13
insert_before("# 14. Motion and simulation", """## 13.10 Separate the document model from the scene

Details are in `references/interaction-systems.md`.

- For anything a visitor creates or changes (configuration, arrangement, diagram, assembled product), keep a document model: configuration, constraints, and presentation. The 3D scene is rendered from it, not used as the database.
- Represent completed actions as commands (`ADD_MODULE`, `CHANGE_FINISH`, `CONNECT_COMPONENTS`, …) that pass through rules and validation before they change the document. Commands give undo, redo, history, save, export, and renderer independence.
- Write the constraint checks before the controls: compatibility, occupancy, orientation, dimensions, load, required supports. Visual proximity is not compatibility; snap only when the connection is valid.
- Manage pointer gestures as a defined sequence: `pointerdown` → mode and object → pointer capture → store start state → move with snapping → preview → `pointerup` validate and commit → `pointercancel` restore → release capture. Set `touch-action` per region so page scrolling still works.

## 13.11 Make tools and modes explicit

- One active tool interprets input at a time (select, hand, move, rotate, measure, connect, annotate, place, erase). Show the active mode clearly.
- Model tools as state machines (idle → hover → pressed → dragging → validate → commit/cancel). Block invalid transitions and always clean up on release or cancellation.
- Multi-selection supports additive and area selection, group transformation around a group pivot, clear feedback, and recovery. Grouping does not merge identities.
- Centralise coordinate conversion (client, canvas, world, object, grid). Undo/redo stores document state; camera, selection, tool, and open panels are session state.

## 13.12 Persistence and versioned documents

- Save the document after a committed command and a short idle period, not on every pointer move. Report saved only after the store confirms.
- Store a schema version. On load: detect version → migrate → validate → keep unsupported fields → report unrecoverable data.
- Add real-time collaboration only when the product needs it; then define locks, conflict handling (OT, CRDT, last-write-wins, server authority), and whose action undo may reverse.

## 13.13 Node and graph editors

- Choose the graph type first: data-flow, dependency, relationship, assembly, state, hierarchical, or procedural. Enforce its connection rules.
- Nodes are typed components with inputs, outputs, accepted data types, required inputs, configuration, and validation. Validate the graph before rendering (required inputs connected, compatible types, no unsupported cycles, output node present, values in range). Use topological order for acyclic graphs and an explicit strategy for cycles.
- Separate graph evaluation from graph UI; cache node outputs by input signature and recompute only invalidated nodes. React Flow is a suitable foundation for node-and-edge interfaces.

""")

# 7. Workflow additions (chapter 19)
old_wf = "## Phase 2 — Research and creative direction\n\n1. Gather targeted references."
new_wf = """## Phase 2 — Research and creative direction

1. Assess existing brand assets and decide the identity assignment (apply, extend, flex, create, or project art direction).
2. Gather targeted references, including one or two from outside the immediate category; extract principles, not appearances."""
assert old_wf in s
s = s.replace(old_wf, new_wf, 1)
old_wf2 = "4. Create the art-direction sheet and design tokens.\n5. Define a short anti-pattern list specific to this project."
new_wf2 = """4. Write the metaphor and check it against the rejection test; record the creative decision and rejected alternatives.
5. Create the art-direction sheet, design tokens, and (when relevant) the brand specification with fixed, flexed, and free elements.
6. Define a short anti-pattern list specific to this project."""
assert old_wf2 in s
s = s.replace(old_wf2, new_wf2, 1)
old_wf3 = "Use the actual browser when available. Capture the initial view, intermediate sections, final sections, and important interaction states. Test desktop, tablet, and mobile. Inspect errors, network failures, and performance."
new_wf3 = """Use the actual browser when available. Capture the initial view, intermediate sections, final sections, and important interaction states. Test desktop, tablet, and mobile. Inspect errors, network failures, and performance. Test behaviour journeys, not only element presence; keep screenshot states deterministic; combine automated accessibility checks with manual keyboard, focus, reduced-motion, and screen-reader checks."""
assert old_wf3 in s
s = s.replace(old_wf3, new_wf3, 1)

# 8. Acceptance checklist additions
anchor = "### 3D and assets\n"
assert anchor in s
insert_before(anchor, """### Identity, composition, and meaning
- [ ] The concept has a subject-specific metaphor or creative logic that can be explained in one sentence.
- [ ] The first viewport has a clear dominant subject, readable heading, and one primary action.
- [ ] The hierarchy survives the grayscale test and the thumbnail test.
- [ ] The subject silhouette is readable without detailed materials or post-processing.
- [ ] Section compositions vary for rhythm while sharing one visual identity.
- [ ] Typography roles are consistent; body line length is controlled; long text, Arabic/RTL content, and zoom are tested where relevant.
- [ ] Brand fixed elements (logo, type, primary colours) are preserved; flexed variations stay inside the rules.
- [ ] Interactive elements are visually distinguishable from decoration and have clear hover, selected, and focus states.
- [ ] Generated graphics use a stored seed and pass the variation tests (default, extreme, dense, long text, mobile, reduced motion).

### Interaction systems and editors
- [ ] Interactive applications keep a document model separate from rendering, with commands and validation.
- [ ] Interaction modes and active tools are explicit; pointer cancellation restores state; page scrolling is not blocked.
- [ ] Undo/redo, save/restore, and schema migration work where the product promises them.
- [ ] Node or graph interfaces enforce typed connections and validate before rendering.

""")

# 9. Chapter 21 addition before reference library
insert_before("# 22. Reference library", """## 21.7 Work as a production partner

- Treat the roles of creative director, UX designer, technical architect, 3D artist, motion designer, developer, QA, and visual reviewer as responsibilities in one workflow.
- Pass explicit decision gates: requirements understood → concept relevant → experience flows make sense → architecture fits → prototype works in a browser → content and function complete → critical defects resolved → reviewed on target conditions.
- State hypotheses, not wishes. "The hero feels generic because the product occupies too little of the composition" leads to a testable change.
- Classify feedback before acting: functional defect, technical defect, visual defect, usability defect, creative preference, content defect. Fix functional defects instead of debating them.
- Base visual critique on four evidence layers: screenshots, DOM/structure, behaviour, and technical traces. Report defects as finding, impact, evidence, correction, validation; fix critical and high priority first.
- A test-repair agent that makes a failing test pass does not prove the application is correct. Check whether the test, the selector, or the expectation was wrong before changing either.

""")

# 9b. Animation details
insert_before("# 15. Sound and audiovisual direction", """## 14.9 Retargeting, root motion, and constraint animation

- Retargeting moves a clip from one skeleton to another (for example `SkeletonUtils.retargetClip`). Check foot contact, sliding, wrist twist, and hip height, and declare one locomotion owner (root motion or in-place).
- Verlet integration (x' = x + (x − x_prev) + a·dt²) suits ropes, cloth, hair, and secondary motion when paired with a constraint solver. Damping comes from velocity damping, not from clamping positions alone.
- Reuse clips with independent playback by cloning the skinned hierarchy, and stop actions before uncaching clips to avoid leaks.
- Probe the running app for animated joint counts, update cost, skinned vertex counts, morph targets, and physics step time before adding more simulation.

""")

# 10. Reference library additions
insert_before("## Research and design\n", """## Creative, identity, and interaction references
- NN/g visual design principles: https://www.nngroup.com/articles/visual-design-principles/
- NN/g proximity and grouping: https://www.nngroup.com/articles/gestalt-proximity/
- USWDS typography: https://designsystem.digital.gov/components/typography/
- Apple Human Interface Guidelines — typography: https://developer.apple.com/design/human-interface-guidelines/typography
- MDN variable fonts: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_fonts/Variable_fonts_guide
- MDN SVG filters: https://developer.mozilla.org/en-US/docs/Web/SVG/Element/filter
- MDN SVG textPath: https://developer.mozilla.org/en-US/docs/Web/SVG/Element/textPath
- MDN container queries: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries
- MDN Pointer Events: https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
- CSS Grid subgrid: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Subgrid
- tldraw tool architecture and persistence: https://tldraw.dev/
- React Flow connection validation: https://reactflow.dev/
- XState state machines: https://stately.ai/docs/xstate
- Troika Text: https://github.com/protectwise/troika/tree/main/packages/troika-three-text
- Three.js creating text: https://threejs.org/docs/#manual/en/introduction/Creating-text
- BBC R&D visual identity (rule-based identity): https://bbc.github.io/rd-visual-id/
- p5.js noise reference: https://p5js.org/reference/p5/noise/

""")

# 11. Final rule version note
old_tail = "# 23. Final governing rule"
new_tail = "# 23. Final governing rule"
assert old_tail in s
s = s.replace("**The finished website should feel intentional in its smallest details and coherent as a complete experience. Make the right thing, not the most complicated thing.**",
              "**The finished website should feel intentional in its smallest details and coherent as a complete experience. Make the right thing, not the most complicated thing.**\n\n---\n\nVersion 2.1 extends v2.0 with research sections 150–207 (interaction systems, editors, creative direction, composition, brand identity, and generative visual systems). See `CHANGELOG.md`.", 1)

out = ROOT / "_skill-v2.1" / "SKILL.md"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s, encoding="utf-8", newline="\n")
print("v2.1 SKILL.md chars:", len(s), "lines:", s.count("\n") + 1, "(v2.0 was", len(src), "chars,", src.count("\n") + 1, "lines)")
