# Generative visual systems, typography, SVG, and responsive generation (reference)

Load this file when a project needs an original graphic or typographic language: generative identity, editorial graphics, kinetic typography, procedural illustration, or rule-driven layouts. Summarizes research sections 181–195.

## 1. Generative identity and controlled variation

A generative system is a set of rules that produces many related compositions inside one recognisable identity.

- Fixed identity layer: core colours, typography, primary geometry, brand proportions, spacing, material character. Generative variation layer: positions, pattern density, rotation, scale variation, repetition, line direction, shape distribution, motion parameters.
- Visual grammar: base geometry (circles, lines, arcs, polygons), placement rules (alignment, radial, grid), variation rules (scale, rotation, density), constraints (max overlap, min spacing, boundaries), identity rules (palette, line weight, proportions).
- Seeded randomness: use a deterministic seeded generator (e.g. a 32-bit LCG) for every generated decision; change seeds during exploration; store the approved seed in the final configuration. Never use seeded randomness for anything security-related.
- Controlled variation beats uniform randomness: primary/secondary groups, a distribution pattern, a few emphasised elements, repeated structure, controlled irregularity (for example 70% small, 20% medium, 10% large shapes). Weighted sampling, spatial constraint, and clustering produce balance.

## 2. When to use generative graphics

Use them when the identity benefits from rule-based variation: brand language, topographic identity, kinetic typographic identity, algorithmic geometric identity, interactive generative sculpture. Do not force procedural graphics on every site. Anti-patterns: random geometric backgrounds without a concept; noise as sophistication; distorting every heading; all content in 3D text; variable fonts ignoring readability; constant text animation; patterns unrelated to the subject; unlimited variations without evaluation; SVG filters replacing illustration; the same treatment on every project; mobile as a smaller desktop; complex graphics over meaningful content.

Principle: generative design makes an identity more distinctive, not a website more complicated.

## 3. Procedural typography

Levels: (1) parametric (weight, width, spacing), (2) layout generation, (3) kinetic, (4) geometric transformation (paths, repetition, distortion, layering), (5) spatial (3D geometry). A word used as artwork may distort; a heading that explains a product must stay readable.

- Variable fonts: registered axes `wght`, `wdth`, `slnt`, `ital`, `opsz`, plus optional custom axes (case-sensitive). Declare `font-weight: 100 900` in `@font-face` only if the file contains that range. Prefer high-level CSS (`font-weight`, `font-stretch`, `font-optical-sizing`); use `font-variation-settings` only for axes plain CSS does not expose.
- Optical sizing changes letterforms with size, not just size itself. Fluid sizing example: `font-size: clamp(3.5rem, 9vw, 10rem); line-height: 0.88;`.
- Animate axes with transitions, not every frame if avoidable. Changing axes can change line wrapping and text dimensions: measure again, avoid layout movement, limit continuous axis changes, and offer static or reduced-motion states for constant effects. The price of a continuous axis animation is worth it only when motion carries meaning.
- Map axes to meaning: expansion → widen; precision → weight/spacing become controlled; pressure → compress; acceleration → slant/width; emphasis → weight on selected words; fluidity → gentle custom axes; stability → settle into a regular structure.
- Animate words inside a heading, not the whole block, while keeping one semantic text node for screen readers and copy-paste.
- Typographic illustration (circular, portrait, topographic, spiral, architectural) should be evaluated for legibility, aesthetics, and semantics.

## 4. SVG as a procedural engine

- Elements: `path`, `circle`, `rect`, `polygon`, `line`, `polyline`, `text`, `textPath`, `clipPath`, `mask`, `filter`. `textPath` aligns lettering to curves; path commands M, L, H, V, C, Q, A, Z build custom shapes (for example arcs placed by polar coordinates).
- Filters: `feGaussianBlur`, `feOffset`, `feColorMatrix`, `feTurbulence` (Perlin noise: frequency, octaves, seed, tiling), `feDisplacementMap`, `feMorphology`, `feBlend`, `feComposite`, `feMerge`. Chain them as a pipeline (noise → displacement → colour → composite).
- Keep a clean readable text layer separate from the displaced decorative copy.
- Performance: filter region size, source size, blur radius, primitive count, overlapping filtered elements, animated parameters. Use small localised filters; validate at target sizes; a too-small region clips the effect, a huge one wastes work.
- Use a limited filter set as a design language, not every effect at once.
- Export hygiene: sensible `viewBox`, no duplicated paths, reuse shapes, remove unused definitions, limit coordinate precision, unique IDs, accessible descriptions. Do not convert all text to paths; keep an editable source and outline only when required.
- Progressive enhancement: static artwork visible, displacement/animation optional, readable core text. Animation roles: narrative, interactive, ambient — prefer the first two; the whole page does not need constant motion.

## 5. Layouts and procedural illustration

- Grid: max content width, columns, gutters, margins, section spacing, alignment points, breakpoints. CSS Grid for structure, `subgrid` for aligning image, heading, text, metadata, and CTA across cards; container queries (`container-type: inline-size`) for reusable sections.
- Layout grammar: choose a composition (single feature, split, asymmetric) → place primary content → supporting content → breathing room → verify text measure → verify responsive behaviour.
- Content-aware layouts: short statement → large type and space; long text → narrow column; product photo → large visual plus details; 3D → dedicated interaction area; comparison → aligned columns; data → stable chart region; collection → variable grid; process → timeline.
- Responsive layout is a design decision: can the object move below the heading, can the headline wrap, does the mobile camera need its own composition, can the panel collapse, should the object simplify, is the CTA still discoverable? Identity stays through typography, colour, imagery, spacing, material, motifs, hierarchy.
- Procedural illustration: build from a small vocabulary (curves, circles, polygons, lines; fills, outlines, hatching, textures; clusters, repetition, spatial relations; scale, rotation, deformation, density). Flow fields θ(x,y) = 2π·N(x,y), direction v = (cos θ, sin θ); let fields respond to the subject (silhouette, footprint, pointer, scroll). Topographic contours come from a scalar field f(x,y) = c. Layer generation: composition → primary geometry → secondary shapes → fine detail → typography; detail never destroys the primary. Review as an art director and remove elements freely.

## 6. 3D typography

| Method | Use |
|---|---|
| HTML/CSS | Main content and interface text (default and fastest) |
| SVG text | Decorative compositions, path lettering |
| Canvas texture | Simple labels on surfaces |
| Bitmap/SDF text | Many dynamic labels (for example Troika Text) |
| Extruded geometry | Physical lettering: shadows, materials, thickness, installation |

Keep three layers separate: semantic HTML text (source of truth), graphic text (SVG), spatial text (labels, physical lettering). Physical lettering is justified when text is part of the architecture or interacts with geometry. Troika Text supports TTF/OTF/WOFF, SDF atlases, kerning, ligatures, right-to-left and joined scripts; call `sync()` after layout changes and `dispose()` when done. Test Arabic shaping, ligatures, mixed text, numerals in RTL, punctuation, fallback fonts, long labels, wrapping, baseline. Batch and reuse: share fonts and materials, add spatial labels only when useful, avoid shadows on every label, rebuild text only when content changes.

## 7. Real-time generative graphics

- Inputs: pointer position, scroll progress, selected object, audio amplitude, content category, scene, time, user configuration. Each input drives a few appropriate parameters, not unrelated effects.
- Noise gives smooth coherent variation; seed it for reproducibility. A strong system follows one underlying field, keeps groups, varies density with the composition, responds to the visitor, and preserves identity; a weak one moves every particle independently.
- Layer motion frequencies: slow (structure), medium (primary variation), fast (detail) — never equally strong.
- Interaction falloff: I(d) = exp(−d² / (2σ²)); respond locally and recover smoothly after release.
- Separate generation (structural composition from creative parameters) from playback (how it evolves).
- Content-driven parameters: the same grammar changes with the subject (residential softer, industrial geometric, landscape contours, commercial modular, historical archive-like).
- Sound mapping: low → large structure, mid → primary pattern, high → small detail; smooth, bound, and keep sound secondary.
- Scroll graphics show progress or information (network connects, shape completes, type clarifies, layers separate, timeline develops), never colour change every few hundred pixels.
- Graphic state model: chapter, progress, pointer influence, audio intensity, selected category. Derive all parameters from it so reduced-motion can use a static composition from the same grammar. Influence hierarchy: chapter → scroll → pointer → sound.

## 8. Responsive generation and engine structure

- Three answers to small screens: scale, simplify, or generate a different composition from the same grammar (often best). Container-based sizing (`cqi`) matches the component's real space.
- Complexity tiers: full → reduced → simplified → static → fallback. Each keeps the identity; an art-directed simplification, not a stripped page.
- Constraints across breakpoints: title visible, visual recognisable, no clipped essential label, CTA discoverable, text legible, decoration never hides primary content, density bounded.
- Engine parts: design specification (identity, rules, allowed variations), generation (geometry, typography, composition, pattern), interaction (pointer, scroll, selection, data), renderer (SVG, Canvas 2D, HTML/CSS, SDF/geometry, Three.js, shader, pre-rendered), quality control (composition, responsive, readability, performance).
- Pick the simplest renderer that meets the visual requirement. Validate the specification before rendering (colours set, shape count within limits, text readable, space available, seed stable, parameters in bounds, renderer suitable, reduced-motion compatible). Keep the specification, seed, version, inputs, and renderer with the output so the graphic is reproducible and editable.
