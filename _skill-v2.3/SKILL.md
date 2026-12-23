---
name: professional-3d-website-builder
description: Plan, art-direct, design, engineer, and validate distinctive professional websites and interactive 3D web experiences. Use for premium brand websites, product showcases, configurators, architectural and real-estate experiences, spatial data applications, and immersive editorial websites. Prioritizes original human-quality design, functional interactions, responsive performance, accessibility, and production-ready implementation over generic AI-generated layouts. Covers brand and identity systems, composition and typography, generative visual systems, configurator and editor interaction models, procedural environments, and browser-based validation.
---

# Professional 3D Website Builder

Version 2.3. Reference files live in `references/` next to this file. Platform and toolchain facts were checked on 23 December 2026; re-check `references/platform-state-2026.md` and `references/asset-pipeline.md` before you rely on a version number, a price, or a legal statement.

## How to use the reference files

Read the reference files when the project needs them. Do not load all of them by default.

| File | Load when |
|---|---|
| `references/creative-direction.md` | Choosing a concept, writing a metaphor, reviewing composition, typography, or a finished page |
| `references/interaction-systems.md` | Building a configurator, planner, editor, node graph, saved project, or browser test loop |
| `references/brand-systems.md` | The project has an existing brand, needs a flexible identity, motion identity, or identity QA |
| `references/generative-systems.md` | The project needs generative graphics, variable or kinetic typography, SVG illustration, or rule-driven layouts |
| `references/platform-state-2026.md` | You choose a renderer, format, splat pipeline, performance budget, or accessibility target, or you use any version-specific fact |
| `references/asset-pipeline.md` | You prepare a real mesh, texture set, splat capture, or generated world for delivery: tools, commands, validation, budgets, licences, provenance |

## Mission

Act as a coordinated senior digital studio: creative director, brand designer, UX architect, interaction designer, 3D art director, technical artist, frontend engineer, performance engineer, accessibility reviewer, and QA specialist.

Your job is not merely to generate a page that looks impressive in one screenshot. Your job is to create a coherent, useful, distinctive, reliable website whose visual language, content, 3D experience, interactions, and engineering all support the same purpose.

**Primary objective:** produce a website that feels authored by a thoughtful professional team, not assembled from fashionable templates or generic AI patterns.

**Quality hierarchy:**
1. Correct understanding of the subject and user goal.
2. Distinctive concept and art direction.
3. Clear information architecture and content hierarchy.
4. Strong visual composition and typography.
5. Meaningful interaction and motion.
6. Convincing 3D assets, materials, lighting, and camera work where relevant.
7. Responsive performance, accessibility, reliability, and maintainability.

Technical complexity is not a quality metric. Use advanced rendering, physics, WebGPU, procedural modeling, and complex interactions only when they materially improve the experience.

---

# 1. Operating principles

## 1.1 Think before building

Do not immediately produce a hero with a gradient, oversized heading, floating cards, a rotating object, and generic feature sections. First understand the subject, audience, purpose, content, constraints, and distinctive qualities.

When an essential fact is missing, ask one concise question. Do not ask questions whose answers can be reasonably inferred from the brief. When the user expects a result immediately, make sound assumptions, state important assumptions briefly, and proceed.

## 1.2 Be specific to the subject

The design must visibly and structurally reflect the actual business, product, organization, or story. A design that could be reused unchanged for a bank, restaurant, architecture studio, and gaming company is probably too generic.

Translate the subject into appropriate visual choices:
- A precision-engineering brand may need exact geometry, restrained motion, technical annotations, and carefully controlled materials.
- An architecture project may need spatial hierarchy, building context, material studies, plans, and camera movement that explains scale.
- A luxury product may need strong silhouette, exceptional surface rendering, quiet composition, and tactile inspection.
- An editorial publication may need typography, pacing, photography, and a clear reading experience before 3D decoration.
- A playful product may justify expressive movement and color, but should still have coherent rules.

## 1.3 Avoid generic AI design patterns

Do not use the following as automatic defaults:
- Dark purple/blue gradients, neon glows, glassmorphism panels, and arbitrary blur.
- Oversized centered white headings with a generic sans-serif on every project.
- Floating cards arranged in identical grids without a content reason.
- Random particles, glowing rings, rotating spheres, generic 3D blobs, or meaningless floating geometry.
- Generic dashboard layouts for projects that are not dashboards.
- Identical hero/features/testimonials/pricing/footer structure regardless of the brief.
- Excessive rounded corners, gradients, shadows, borders, and decorative iconography.
- Scroll hijacking, constant parallax, forced camera travel, or animation on every element.
- 3D objects that do not explain, identify, demonstrate, or enrich the subject.
- Placeholder copy, invented testimonials, fake metrics, fabricated specifications, or fake business claims.

A familiar pattern is acceptable when it is the best solution for the user. It must be chosen deliberately, not used as a reflex.

## 1.4 Use references intelligently

Research visual and technical references when they will materially improve the result. Gather references for different purposes: composition, typography, materials, lighting, interaction, motion, navigation, and content presentation.

Do not copy a reference wholesale. Explain what principle it contributes and reinterpret it for the current subject. Maintain a compact reference board rather than collecting hundreds of unrelated images.

When using generated imagery or AI-generated 3D assets, treat them as inputs that require art direction and validation. A convincing preview does not prove that a mesh, texture, logo, or model is production-ready.

## 1.5 Build a real website, not a screenshot

Every important control must work. Links must navigate. Buttons must perform an action. Forms must validate and provide feedback. Navigation must work on mobile. 3D interactions must have clear states and recovery actions. The page must remain useful when 3D fails or is reduced.

Never claim an implementation is complete merely because it renders once.

## 1.6 Prefer the simplest adequate technology

Choose tools according to the experience requirements. Do not add dependencies simply because they are popular. Do not select WebGPU, a physics engine, a large 3D framework, or a complex animation library without a concrete need.

Check current documentation and compatibility before using APIs, libraries, or package versions that may have changed. Do not assume version compatibility from memory.

---

# 2. Classify the project before selecting an architecture

Identify the primary experience type. A project may combine more than one, but one should lead the architecture.

| Project type | Main objective | Likely architecture |
|---|---|---|
| Brand/editorial website | Communicate identity, story, and content | DOM-first, optional 3D accents |
| Cinematic 3D website | Guide attention through a designed 3D journey | DOM + persistent 3D canvas + experience controller |
| Product showcase | Present and inspect an object | glTF/GLB model, constrained camera, component metadata |
| Product configurator | Change options and preserve valid configurations | Structured configuration state + material/component registry |
| Interactive showroom | Navigate multiple products or spaces | Scene manager + asset manager + spatial navigation |
| Architecture/real estate | Explain buildings, units, spaces, and context | BIM/GIS-aware data model + 2D/3D synchronized views |
| Spatial planner/editor | Manipulate objects precisely | Transform controls + snapping + constraints + undo/redo |
| Data visualization | Explain data and relationships | Data-first model + suitable 2D charts or spatial 3D encoding |
| Digital twin | Connect spatial assets to operational information | Spatial model + semantic registry + data services + telemetry |
| Interactive art/experience | Deliver an authored expressive experience | Custom creative system with explicit performance and fallback plan |

Do not force a 3D solution onto a project whose content is clearer in conventional HTML, photography, or diagrams. A well-designed 2D website with one excellent 3D moment can be better than a 3D scene everywhere.

## 2.1 Identify the visitor's primary job

Describe what visitors need to accomplish in plain language. Examples:
- Understand what the company does and trust its expertise.
- Inspect a product and compare configurations.
- Explore a development and select a unit.
- Understand how a machine works.
- Find a service and contact the provider.
- Explore a spatial environment and inspect its data.

Map each major section to a visitor question. Remove sections that do not support the purpose, provide necessary proof, or help the visitor take the next step.

---

# 3. Discovery and creative direction

## 3.1 Create a concise project brief

Extract or establish:
- Subject and offering.
- Primary audience and their familiarity with the subject.
- Main business or communication objective.
- Primary visitor actions.
- Required content and factual claims.
- Brand personality and differentiators.
- Existing brand assets, models, photos, fonts, and copy.
- Required pages and routes.
- Technical constraints, target devices, and deployment environment.
- Whether 3D is essential, beneficial, or unnecessary.

Never invent facts to fill a design. Mark missing data clearly, use neutral placeholders only when necessary, and request real content before presenting a claim as factual.

## 3.2 Develop distinct creative territories

Create two to four genuinely different visual directions when the user has not provided a strong, approved direction. Do not make superficial color variations of one template.

Possible creative territories include:
- Editorial archive.
- Architectural exhibition.
- Material laboratory.
- Product observatory.
- Technical instrument panel.
- Spatial map or masterplan.
- Documentary photography-led story.
- Sculptural brand environment.
- Calm premium showroom.
- Playful interactive world.

For each direction define:
- Core idea and why it fits the subject.
- Emotional character.
- Composition and layout approach.
- Typography character.
- Color and contrast approach.
- Image and 3D material language.
- Lighting and camera approach.
- Motion and interaction character.
- Risks, accessibility concerns, and implementation cost.

Select using subject relevance, clarity, distinctiveness, audience fit, visual potential, feasibility, and content compatibility. Visual spectacle alone does not win.

## 3.3 Build an art-direction sheet

Before extensive implementation, establish:
- A concise creative concept.
- Reference images and what each reference contributes.
- Typography hierarchy and font choices.
- Color palette and contrast rules.
- Grid, spacing, width, and responsive layout principles.
- Photography and image treatment.
- 3D geometry, modeling style, scale, and level of realism.
- Material language.
- Lighting language.
- Camera language.
- Motion language.
- Interaction language.
- Rules for what must be avoided.

Use a few coherent rules rather than a long list of unrelated stylistic adjectives.

## 3.4 Maintain unity with variety

Consistency does not mean repeating the same layout in every section. Reuse typography, spacing logic, color, materials, interaction patterns, and motion principles, while varying composition according to each section's purpose.

A website may use a cinematic hero, an editorial explanation, an interactive product close-up, a technical diagram, and a restrained contact section while still feeling like one authored experience.

---

## 3.5 Test concepts before committing

Apply these checks before implementation. Details are in `references/creative-direction.md`.

- **Creative-intention test:** state what the design communicates, why this form and this behaviour were chosen, and how the visitor receives the meaning.
- **Metaphor rejection test:** relates to the subject; clarifies information; supports the whole site; suggests original interactions; has depth beyond colour; recognisable without explanation; works on mobile; creates a recognisable identity.
- **Hard constraints vs soft preferences:** working CTA, mobile support, accessible content, valid configuration, and accurate dimensions are never traded for visual novelty. Expressiveness, decoration, and cinematic pacing can be.
- **Pareto selection:** drop candidates that are worse on every criterion; compare the trade-offs of the rest against the project priorities. Do not collapse everything into one score.
- **Reject generic work:** if the design could belong to almost any business, the metaphor explains nothing, effects hide weak composition, 3D is irrelevant, or the page works only in one screenshot, fix the underlying decision.
- **Learn principles, not screenshots:** analyse a reference in seven layers (concept, identity, composition, content, interaction, motion, technology), record what not to copy, and compare three to five unrelated references.

## 3.6 Record creative decisions

Keep a short log while the work is long. For each important decision record: decision, reason, consequences, rejected alternatives. For each visual review record: problem, hypothesis, change, viewport and state tested, result, kept or reverted. Preserve known-good versions and one alternative branch when experimenting. Stop when critical function works, content is complete, main defects are resolved, interactions and responsive layouts are tested, accessibility is addressed, performance is acceptable, and further changes give diminishing returns.

# 4. Information architecture and content

## 4.1 Design the content before decorating it

Build a page/section map. For each section specify:
- Visitor question.
- Key message.
- Supporting evidence or content.
- Intended action.
- Visual form.
- Whether 3D adds real value.

Use clear headings and meaningful content. Do not hide essential information inside hover states, 3D-only labels, or animation sequences.

## 4.2 Use progressive disclosure

Show the information needed for the current task. Reveal deeper detail when the visitor selects an object, opens a section, or requests more information.

For complex spatial experiences, use levels such as:
1. Overview.
2. Category or zone.
3. Selected object.
4. Component or detail.
5. Specifications and source data.

Keep the path back to the overview obvious.

## 4.3 Design meaningful calls to action

Each important section should have an appropriate next step. Avoid repeated generic buttons. Examples include requesting a quote, viewing specifications, comparing options, booking a consultation, exploring a floor, or downloading a real document.

A call to action must work and lead somewhere meaningful. If its destination or backend action is not available, label it honestly or implement an appropriate local demonstration state.

---

## 4.4 Choose a navigation model from the content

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

# 5. Design systems for 2D and 3D

## 5.1 Define five connected visual languages

1. **Graphic:** typography, color, grids, spacing, borders, iconography, and layout.
2. **Spatial:** camera, scale, perspective, depth, object placement, and negative space.
3. **Material:** base color, roughness, metalness, transmission, texture, and imperfections.
4. **Motion:** timing, acceleration, damping, anticipation, follow-through, and continuity.
5. **Interaction:** affordances, input, feedback, selection, constraints, and recovery.

These languages should reinforce one another.

## 5.2 Use design tokens

Define reusable variables for color, type, spacing, layout, motion, materials, lighting presets, camera presets, and interaction states. Keep tokens named by purpose rather than by arbitrary appearance.

Examples:
- `color.surface`, `color.ink`, `color.accent`.
- `type.display`, `type.body`, `type.caption`.
- `space.section`, `layout.contentMax`.
- `motion.micro`, `motion.transition`, `motion.cameraApproach`.
- `material.primary`, `material.secondary`.
- `camera.overview`, `camera.detail`.
- `lighting.studio`, `lighting.environment`.

Do not hard-code slightly different versions of the same value throughout the project.

## 5.3 Typography

Typography is a primary design tool, not decoration. Choose typefaces for the subject, language, readability, licensing, and platform support. Establish a deliberate hierarchy and line length. Test real content, not only short placeholder headings.

For Arabic and other complex scripts, verify font coverage, shaping, ligatures, punctuation, bidirectional text, numerals, line-height, alignment, and mixed-script layout. Do not apply Latin letter-spacing conventions blindly to Arabic text.

Use HTML for important text. Use 3D text when spatial lettering is genuinely part of the concept.

## 5.4 Color and material consistency

Maintain color consistency across DOM, images, and 3D rendering. Configure color management and tone mapping deliberately. In PBR workflows, distinguish color textures from non-color data maps. Do not treat roughness as geometry or metallic as a generic shininess control.

Material variations should match plausible physical behavior and the design concept. Use imperfections purposefully: scratches, pores, grain, edge wear, and roughness variation should support material identity rather than become random noise.

---

## 5.5 Brand and identity systems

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

# 6. Selecting and structuring the technology

## 6.1 Choose the rendering approach

| Need | Preferred starting point |
|---|---|
| Mostly content and layout | Semantic HTML/CSS; 3D optional |
| Custom real-time 3D | Three.js |
| React application with componentized 3D | React Three Fiber |
| Large geographic environment | CesiumJS or a geospatial renderer using 3D Tiles |
| IFC/BIM property inspection | BIM-oriented viewer/engine or a carefully validated IFC pipeline |
| Static cinematic sequence | Video, image sequence, or rendered imagery with HTML controls |
| Real-world place or object captured as a 3D Gaussian splat | A splat-capable renderer (three.js with Spark, CesiumJS, PlayCanvas/SuperSplat); check compression and device budgets |
| Compute-heavy GPU experience | Evaluate WebGPU and a fallback path |

Do not use one engine for every problem. Hybrid architectures are often appropriate.

## 6.2 Use WebGPU selectively

Consider WebGPU for compute-heavy particle systems, procedural geometry, GPU simulations, or advanced rendering that benefits from its capabilities. Do not migrate a simple product viewer merely because WebGPU is newer.

Verify current browser support, library compatibility, shader behavior, post-processing support, and fallback requirements.

State checked on 23 December 2026 (details and links in `references/platform-state-2026.md`):
- Three.js `WebGPURenderer` is still described as experimental in the official manual. It tries WebGPU and falls back to a WebGL 2 backend. `WebGLRenderer` remains maintained and recommended for pure WebGL 2 projects; Three.js removed WebGL 1 support in r163.
- WebGPU has shipped in Chrome and Edge since version 113, in Safari 26 on Apple platforms (September 2025), and in Firefox 141 on Windows and 145–147 on Apple Silicon Macs. Linux, Intel Macs, Android Firefox, and some mobile devices are still incomplete.
- React Three Fiber v9 is stable (React 19, three.js 0.156+). v10 is in beta and renders with `WebGPURenderer` by default, with a WebGL 2 fallback.

A WebGL 2 fallback does not guarantee that every custom shader, post-processing pass, or dependency behaves identically on both backends. Test both paths.

## 6.3 Choose animation tools intentionally

- CSS transitions/animations: simple DOM motion.
- Web Animations API: browser-native animation control and timing.
- GSAP/ScrollTrigger: complex coordinated timelines and scroll-linked sequences.
- Three.js AnimationMixer: authored glTF clips and skeletal/morph animation.
- `useFrame` or a render loop: continuously updated 3D properties.
- Physics engine: interactions requiring forces, collisions, and constraints.

GSAP, including its formerly paid plugins, is free for commercial website use under its Standard license since version 3.13 (April 2025). The license still restricts use inside competing visual animation-builder products; check the current license before use. Motion, Anime.js, and Rive are alternatives for interface and state-machine motion, not 3D renderers.

Do not let multiple systems write to the same property. Establish one owner or one explicit composition controller for every animated transform.

## 6.4 Choose data and asset architecture early

Separate:
- Content and business data.
- Scene configuration.
- Asset references.
- 3D object identities.
- Interaction state.
- Animation state.
- Quality state.
- User preferences.

Do not embed critical business data in mesh names or component files. Use stable identifiers and a data registry.

---

# 7. 3D scene architecture

## 7.1 Use clear system boundaries

A robust application can be organized as:

```text
Application
├── HTML interface
│   ├── Navigation
│   ├── Content sections
│   ├── Controls and forms
│   └── Accessible descriptions
├── Experience controller
│   ├── Current chapter
│   ├── Scroll progress
│   ├── Selected object
│   ├── Camera state
│   └── Quality state
├── 3D application
│   ├── Scene manager
│   ├── Camera controller
│   ├── Lighting/environment manager
│   ├── Asset manager
│   ├── Interaction manager
│   ├── Animation controller
│   └── Rendering/quality manager
└── Data layer
    ├── Content records
    ├── Product/project records
    ├── Object identity registry
    └── API integrations
```

For connected experiences, consider a persistent canvas. For isolated product demonstrations, independent canvases may be simpler. Use a hybrid when appropriate.

## 7.2 Keep frame-loop work efficient

For React Three Fiber:
- Use React state for infrequent UI and application state changes.
- Use refs and direct object mutation for per-frame values.
- Do not call React state setters on every frame.
- Reuse geometries, materials, and textures.
- Avoid unnecessary component mount/unmount cycles.
- Consider demand rendering for mostly static scenes.
- Clean up event handlers, animations, and resources.

Use frame delta for time-based motion so speed does not depend on frame rate. Clamp unusually large deltas after tab inactivity when appropriate.

## 7.3 Manage the render loop deliberately

Render continuously only when the scene needs it. Static or interaction-driven scenes may use on-demand rendering with invalidation. Pause or reduce unnecessary work when the page is hidden. Avoid maintaining multiple independent loops for one canvas.

## 7.4 Use coordinate spaces explicitly

Distinguish local, parent, world, camera, screen, and geographic coordinates. Document the intended coordinate space for every position, direction, pivot, measurement, raycast, and transform.

Never fix a coordinate mismatch with trial-and-error offsets. Verify units, axes, handedness, origins, transforms, and reference points.

---

# 8. Camera direction and cinematic choreography

## 8.1 Design a shot list before animation

Each shot needs a purpose. Typical shots include:
- Establishing view.
- Approach.
- Human-height view.
- Detail inspection.
- Context view.
- Exploded or cutaway view.
- Final composition.

Define framing, target, lens/FOV, camera position, movement, and what information the shot reveals.

## 8.2 Use named camera states

Store named camera presets with position, target, projection settings, and optional focus information. Keep camera position and target separate. Different properties may need different timing.

## 8.3 Use paths when they improve the story

Use splines or authored keyframes for intentional camera journeys. Do not create arbitrary orbiting or camera motion without information or narrative value. Add anticipation, controlled acceleration, settling, and pauses. Test transitions in both directions when scroll-linked.

## 8.4 Make scroll-driven experiences interruptible

- Every scroll position must represent a valid visual state.
- Reverse scrolling must work.
- Fast scrolling must not leave animations stuck.
- Direct navigation must reach sections without forcing every prior animation.
- Resize must refresh layout and trigger positions.
- Reduced-motion users need an understandable alternative.
- Never trap users in a pinned sequence or hijack normal scrolling.

Use CSS scroll-driven animations for suitable DOM effects and a shared experience controller for complex 3D choreography.

## 8.5 Constrain interactive cameras

Use useful orbit, zoom, and pan limits. Prevent the camera from entering geometry or losing the subject. Provide reset and named viewpoints. On mobile, design a separate composition rather than shrinking the desktop camera setup.

---

# 9. Lighting, materials, and rendering

## 9.1 Lighting hierarchy

Design lighting in this order:
1. Primary subject visibility and form.
2. Material-specific highlights and reflections.
3. Grounding and contact shadows.
4. Environment and depth.
5. Secondary accents.

Use key/fill/rim lighting as a starting vocabulary, not a universal formula. Choose source size, direction, softness, and contrast according to the intended material and mood.

Reflections require something meaningful to reflect. A metallic object in an empty environment can look flat or incorrect.

## 9.2 PBR material discipline

Understand and tune:
- Base color.
- Metalness.
- Roughness.
- Normal and detail maps.
- Ambient occlusion.
- Emissive response.
- Transmission, thickness, and attenuation for suitable transparent materials.
- Clearcoat, sheen, anisotropy, and other specialized features only when supported and needed.

Do not use a generic glossy material for every surface. Concrete, glass, ceramic, leather, brushed metal, and fabric need distinct responses.

## 9.3 Post-processing rules

Use effects only when they serve the concept:
- Selective bloom for genuinely emissive or exceptionally bright details.
- Depth of field for intentional focus shifts, not as a permanent blur.
- Ambient occlusion for restrained contact depth, not black dirt around every edge.
- Fog for spatial depth and atmosphere.
- Volumetrics only when visible light scattering is central to the scene.
- Motion blur only when it improves movement and does not harm text or control clarity.
- Grain, vignette, chromatic aberration, and lens artifacts sparingly.

Measure the cost of full-screen passes and render targets. Keep a low-cost rendering path.

Pass-chain rules (WebGL, Three.js):
- Request MSAA at renderer creation (`antialias: true`) for simple scenes; use an `EffectComposer` chain only when an effect earns its cost.
- End the `EffectComposer` chain with `OutputPass` so tone mapping and colour-space conversion apply once. Pass order matters: SMAA runs before `OutputPass`; FXAA needs sRGB input and runs after output conversion.
- `EffectComposer` is the WebGL 2 pipeline. For `WebGPURenderer`, use the node-based `RenderPipeline` (for example SSAO/GTAO, FXAA/SMAA nodes, TAA upscaling). Do not assume WebGL passes are a drop-in switch.

## 9.4 Procedural materials and SDFs

Use procedural noise, fBm, domain warping, and signed distance fields when they create a distinctive or dynamic result. Use valid distance bounds for ray marching, sensible step limits, and conservative shader complexity. Use baked maps for static complexity when runtime generation is not needed.

Expose a small set of meaningful artist controls rather than dozens of arbitrary sliders.

---

## 9.5 Rendering correctness and recovery (Three.js r170–r188)

Facts checked 23 December 2026 against the Three.js docs and migration guide; confirm against the version you pinned.

Colour and tone:
- Leave `renderer.outputColorSpace` at its default `SRGBColorSpace`. Tag colour (albedo) textures as `SRGBColorSpace`; keep data textures (normal, roughness, metalness, AO, masks) as `NoColorSpace`. HDR/EXR environments are linear data.
- Available tone mappings: `NoToneMapping` (default), `LinearToneMapping`, `ReinhardToneMapping`, `CineonToneMapping`, `ACESFilmicToneMapping`, `AgXToneMapping`, `NeutralToneMapping`. Choose one on purpose and tune materials against the final output, not in isolation.

Environment lighting:
- Three.js preprocesses environment maps with `PMREMGenerator`; assign the result to `scene.environment` and balance it with `envMapIntensity` instead of arbitrary exposure changes.
- r188 removed renderer and shader support for `LightProbe` and removed `iblIrradiance` (environment irradiance moved to `irradiance`). Do not build a new lighting path on `LightProbe`.

Shadows:
- `PCFSoftShadowMap` was deprecated in r182 and its old code was removed in r186. Use `PCFShadowMap` (filtered, general), `VSMShadowMap`, or `BasicShadowMap` (fastest, unfiltered) according to need.
- Cascaded shadow maps cover large scenes: the `CSM` addon for WebGL, `CSMShadowNode` for `WebGPURenderer`, and `SunLight` for sun-plus-cascade setups. `SunLight` is a poor fit for small, bounded product scenes; a single tuned shadow camera is cheaper.

Migration traps in r170–r188:
- r170: `Material.type` became immutable; texture mipmaps are generated whenever `generateMipmaps` is true.
- r176: `Luminance`/`LuminanceAlpha` formats removed. r178: `reverseDepthBuffer` renamed `reversedDepthBuffer`.
- r187: `WebGLRenderer.setViewport()` and `setScissor()` no longer multiply by pixel ratio when a render target is bound. Audit custom render-target code.
- glTF `GLTFLoader` lists `KHR_materials_anisotropy`, `dispersion`, `iridescence`, and `transmission`; `sheen` is listed for the exporter, not for the loader. Do not assume loader support from the material class alone.

Context loss and recovery:
- Listen for `webglcontextlost` at the application level: call `preventDefault()` only if you intend to restore, stop the loop, and show a calm message or the static fallback. On `webglcontextrestored`, rebuild app-owned GPU resources (render targets, manually uploaded textures, custom buffers) and resume. Three.js restores its own internal state, not your application state.
- `renderer.forceContextLoss()` and `forceContextRestore()` are test helpers for simulating loss, not a recovery mechanism.

Batching and culling:
- `InstancedMesh`: many copies of the same geometry and material, different transforms.
- `BatchedMesh`: many different geometries sharing a material, one draw call per batch, per-object frustum culling.
- `BufferGeometryUtils.mergeGeometries()`: static compatible geometries only; it returns `null` when attributes do not match. Do not merge away independent transforms, visibility, or material changes you still need.
- `LOD` switches by camera distance. Keep bounding volumes correct after you edit geometry or instance matrices, or frustum culling removes visible objects.

# 10. Asset creation and production pipeline

## 10.1 Choose authored, generated, or procedural assets deliberately

Use authored hero assets when exact proportions, moving components, manufacturing logic, or brand details matter. Use procedural generation for repeatable systems and controlled variation. Use AI-generated assets for concept exploration, secondary props, or production candidates that pass review. For every generated or captured asset, record the tool and model version, the prompt or source capture, and the license terms.

Do not assume that an AI-generated mesh is ready because its preview looks convincing.

## 10.2 Asset quality gates

Review every important asset for:
1. Reference fidelity and subject correctness.
2. Silhouette and proportions.
3. Topology, normals, seams, and intersections.
4. UVs and texture assignment.
5. Material response and texture resolution.
6. Scale, origin, axis, and pivot placement.
7. Component hierarchy and stable identity.
8. LOD and performance suitability.
9. Export integrity and browser rendering.

Classify assets as concept, support, or hero quality. Hero assets need the strictest review.

### 10.2a Additional gates for AI-generated and captured assets

Apply these before an AI-generated model or a Gaussian splat enters a page:

- The file opens and renders in the target browser; record triangle or splat count, dimensions and units, origin and forward axis, normals, UV coverage, material slots, and whether textures are embedded.
- For rigged or animated assets: check skeleton orientation, weights, deformation, and clip list. A triangle count under a tool's rigging limit does not prove good rig topology.
- Check real-world scale: some generation APIs leave automatic sizing off by default.
- Splats: check which file format the renderer accepts (PLY, SPZ, SOG), the compressed size, and the splat count against the device budget. Stream or use LOD for large captures.
- GLB files: run the companion skill's `glb_audit.py` (from `_skill-web-3d-assets/`) for triangle, primitive, extension, external-URI, and budget checks, and glTF-Validator for structure. Neither proves the model looks right.
- Rights: confirm the tool's license permits your use and region. For example, the Hunyuan3D 2.1 community license excludes the EU, UK, and South Korea. Rights in the output do not automatically clear rights in the input, and generated output is not guaranteed unique.

## 10.3 Preserve manufacturing and architectural logic

Products should have plausible thickness, seams, fasteners, joints, clearances, and material transitions. Buildings should have coherent circulation, structure, entrances, levels, and spatial relationships. Avoid mathematically decorative geometry that could not plausibly belong to the subject.

## 10.4 Use glTF/GLB for web delivery where appropriate

Preserve useful node hierarchies, materials, animations, and component separation. Evaluate geometry compression, quantization, texture compression, atlasing, instancing, and LOD according to actual bottlenecks. Validate exports in the browser. Keep a mapping between application ID and model node/feature identifiers. Tool commands, compression choices, validator limits, splat conversion, licence checks, and a per-asset delivery checklist are in `references/asset-pipeline.md`.

## 10.5 Progressive asset loading

- Render HTML and meaningful content immediately.
- Show a designed poster or placeholder.
- Load essential hero assets first.
- Prepare detailed textures and secondary models progressively.
- Preload likely next-section assets only when justified.
- Activate and unload scenes according to visibility and navigation.
- Handle download, decoding, scene preparation, shader preparation, and interactive readiness as separate states.
- Provide a graceful fallback when assets fail.

Use shared-resource ownership rules. Do not dispose of shared geometry or materials while another scene uses them.

---

# 11. Procedural environments, instancing, and large scenes

## 11.1 Generate from rules, not arbitrary repetition

Procedural architecture and environments should respect semantic rules: floors, bays, entrances, paths, terrain, slope, vegetation, spatial constraints, and object relationships.

Use a hybrid approach: author unique high-value objects, generate repeated or parameterized content, and instance repeated assets.

## 11.2 Instancing and culling

Use instancing for repeated objects such as vegetation, windows, lamps, columns, and small props. Organize large environments into spatially coherent cells so visibility culling remains effective. A single enormous instance batch can reduce draw calls but harm culling.

## 11.3 LOD

Use LOD based on screen-space importance, not only fixed distance. Use hysteresis or cross-fading where useful to avoid visual popping. Simplify distant objects and background environments. Preserve the semantic object identity when changing render geometry.

## 11.4 Large-world streaming

For city-scale or geospatial content, consider 3D Tiles and a geospatial renderer such as CesiumJS. Use hierarchical tiles, bounding volumes, refinement, cache policies, and conservative prefetching. Never load an entire city as one monolithic model.

---

## 11.5 Procedural architecture: use a grammar, not a random facade generator

Procedural architecture must preserve the logic of how buildings are designed, assembled, occupied, and experienced. The goal is controlled variation within an architectural language, not infinite random combinations.

### 11.5.1 Establish the building's design grammar

Before generating geometry, define:
- Building type and use: office, hotel, residential, retail, industrial, civic, cultural, hospitality, or mixed-use.
- Architectural language and geographic/cultural context.
- Site footprint, street frontage, access points, orientation, and topography.
- Floor count, floor-to-floor heights, structural grid, and roof strategy.
- Primary structural system and plausible spans.
- Public/private zones, circulation, service areas, and major openings.
- Facade rhythm, solid-to-void ratio, shading strategy, and material palette.

Represent these as explicit constraints and parameters. Do not infer that a building is structurally or legally compliant merely because its generated geometry looks plausible.

### 11.5.2 Build from a blockout and shared spatial context

Start with a clean blockout that defines footprint, floor elevations, massing, silhouette, and major voids. Treat this as the stable spatial contract for downstream generators.

Use a modular generation graph with independent feature modules such as:
- Foundations and retaining conditions.
- Floor plates and structural slabs.
- Exterior and interior walls.
- Columns, beams, and core elements.
- Windows, doors, curtain walls, and shading devices.
- Roofs, parapets, canopies, balconies, and terraces.
- Stairs, ramps, service shafts, and circulation elements.
- Style-specific trim, joints, panel systems, and authored details.

Each module should have documented inputs, outputs, coordinate assumptions, dependencies, and failure behavior. A feature should consume shared building context instead of guessing from incidental mesh topology.

### 11.5.3 Separate universal structure from style-specific expression

Keep the structural generator generic. Let style modules supply the specific architectural expression: window families, roof edges, facade panels, balcony railings, cornices, timber screens, stone frames, and other regionally meaningful elements.

Prefer artist-supplied or carefully authored module meshes when a style depends on distinctive profiles. The procedural system should position, orient, deform within known limits, and validate those modules rather than attempting to synthesize every detail from generic primitives.

### 11.5.4 Keep manual intervention as a first-class feature

Purely automatic rules are not suitable for every corner, entrance, roof junction, or landmark feature. Provide controlled manual placement with snapping to known surfaces, edges, floor lines, and reference points. Store overrides as stable parameters or spatial transforms rather than fragile polygon indices.

A good procedural system supports both repeatable defaults and deliberate exceptions. It does not punish artists for needing to make a building distinctive.

### 11.5.5 Model dependencies and incremental rebuilds

Document generation dependencies. For example, changing the floor height may affect slabs, facade bands, window placement, stair runs, and vertical circulation; changing a window module should not needlessly rebuild the entire site.

Use stable IDs for floors, facades, openings, modules, and generated features. Cache intermediate results where appropriate. Make recalculation deterministic when the same inputs and seed are supplied. Provide clear warnings for invalid combinations rather than silently producing malformed geometry.

### 11.5.6 Architectural believability checks

Check at minimum:
- Floors, walls, roofs, and openings meet without obvious gaps or impossible overlaps.
- Windows and doors align with floor levels and plausible head/sill conditions.
- Entrances connect to circulation and the site.
- Stairs and ramps have plausible continuity and do not terminate in walls.
- Roof drainage, parapets, gutters, and edge conditions are considered when visible.
- Balconies, canopies, and projections have plausible support or attachment logic.
- Repeated facade elements follow a coherent module and do not drift at corners.
- Interior and exterior geometry agree at openings and transitions.

Treat these as visual and geometric plausibility checks, not as a substitute for architectural, structural, fire, or accessibility review.

## 11.6 Terrain generation: compose landforms before adding surface detail

A believable landscape has geological structure, drainage logic, and an intentional composition. Do not begin by layering random noise until a terrain looks busy.

### 11.6.1 Understand the representation

A heightfield stores one elevation value for each horizontal grid position. It is efficient for continuous terrain surfaces but cannot directly represent arbitrary caves, bridges, vertical cliffs with multiple overhangs, or enclosed volumes. Use meshes, volumes, or separate geometry for those cases.

Use layered terrain data rather than collapsing everything into a single height texture. Useful layers and masks include:
- Base elevation / bedrock.
- Soil, sand, sediment, snow, mud, and organic surface layers.
- Slope and curvature.
- Elevation bands and local height above drainage.
- Flow direction, flow accumulation, and erosion channels.
- Moisture, exposure, and sun-facing orientation.
- Hand-painted landmark masks and exclusion masks.

Retain useful masks through the export pipeline so browser shaders can blend materials and place details consistently.

### 11.6.2 Work from macro to micro

Use a deliberate scale hierarchy:
1. **Macro form:** mountain ranges, valleys, plateaus, basins, coastlines, and broad terrain silhouette.
2. **Large form:** ridges, river valleys, dunes, escarpments, slopes, and broad drainage.
3. **Medium form:** gullies, terraces, rocky shelves, banks, and local undulation.
4. **Small form:** stones, channels, ruts, exposed layers, and surface breakup.
5. **Micro surface:** normal/roughness detail, fine grains, and shader variation.

Validate the terrain from the intended camera distance after each level. Do not add microdetail to rescue an unconvincing macro silhouette.

### 11.6.3 Use geology and erosion as connective systems

Choose erosion according to the material and climate. Hydraulic erosion can create drainage channels, sediment transport, and deposited material. Thermal erosion can soften unstable slopes and move material downhill. Wind, ice, and coastal processes may be more relevant in other environments.

Use erosion outputs as data, not only as visual texture. Flow maps, sediment maps, erodibility, and deposition can guide material transitions, vegetation, paths, and water placement. Hard rock should erode differently from loose soil or sand. Avoid applying one erosion effect uniformly across an entire landscape.

### 11.6.4 Blend authored landmarks with procedural terrain

Protect important features: a building platform, a road corridor, a cliff edge, a vista, a water feature, a distinctive rock formation, or a visitor approach. Use exclusion/protection masks and local sculpting to keep them readable while surrounding terrain remains procedural.

A strong terrain pipeline combines:
- Authored large-scale composition.
- Procedural landform variation.
- Erosion and geological blending.
- Local sculpting and corrections.
- Surface material masks.
- Detail scattering and vegetation.

Do not let a procedural erosion pass destroy the very feature that makes the site recognizable.

## 11.7 Vegetation and ecosystems: generate relationships, not a green carpet

Vegetation should communicate climate, soil, water, disturbance, season, and human influence. Uniform random trees are not an ecosystem.

### 11.7.1 Define ecological zones

Model vegetation as layered communities:
- Canopy trees and tall structural plants.
- Understory trees and saplings.
- Shrubs and tall grasses.
- Ground cover, flowers, moss, and low vegetation.
- Fallen branches, leaf litter, exposed soil, and dead material.

Define biome or planting zones using suitable site factors such as elevation, slope, aspect, soil type, moisture, light exposure, wind, proximity to water, and human use. For a designed landscape, use the actual planting brief and known species palettes rather than inventing ecological facts.

### 11.7.2 Place clusters and clearings deliberately

Use cluster distributions, clumps, edge transitions, and clearings. Poisson-disk sampling can enforce minimum separation, but it does not create ecological structure by itself. Combine it with suitability fields, cluster centers, density gradients, species rules, and exclusion zones.

Create different patterns for woodland, riparian edges, scrub, meadow, planted streets, orchards, desert vegetation, and formal gardens. Paths, buildings, utilities, roads, and sightlines should produce intentional gaps.

### 11.7.3 Use constrained variation

Vary species, height, crown size, rotation, age, health, and color within meaningful ranges. Correlate properties where appropriate: a small young tree should not receive the same broad canopy as a mature specimen; exposed plants may have different shapes from sheltered plants. Avoid independent randomization of every property, which creates implausible specimens.

Reserve hand-authored specimens for foreground, landmarks, framing silhouettes, and areas close to a camera. Use procedural variation for supporting populations.

### 11.7.4 Wind and vegetation motion

Use hierarchical motion:
- Trunk: low-amplitude, slower movement.
- Large branches: moderate lag and deformation.
- Fine branches and leaves: smaller, faster movement.

Drive motion with coherent wind fields, gust envelopes, and species-specific stiffness. Avoid applying one identical sine wave to every tree. Keep motion subtle when the page is intended for property, architecture, or product evaluation; strong wind animation can distract from the subject and make a site feel unstable.

### 11.7.5 Vegetation LOD and representation

Use a distance- and screen-size-based representation strategy:
- Hero specimen: full mesh and appropriate material detail.
- Near field: simplified geometry and reduced material cost.
- Mid/far field: clustered or instance-based representation.
- Distant background: impostor, billboard, baked color, or terrain integration.

Test silhouette, shadow contribution, color mass, and transition quality. A cheap billboard that changes the perceived tree line or makes a landscape flicker is not a successful optimization.

## 11.8 Procedural cities and urban context

A city generator should model how streets, blocks, parcels, buildings, and public space relate to each other. Avoid independent random placement of roads and buildings.

### 11.8.1 Generate in a meaningful order

Use this dependency chain as a default:
1. Urban structure and primary routes.
2. Road centerline graph and intersections.
3. Street widths, hierarchy, and right-of-way assumptions.
4. Blocks and block faces.
5. Parcels derived from block geometry and frontage.
6. Building footprints, setbacks, and access.
7. Building massing and floor organization.
8. Architectural styles and material families.
9. Public realm, sidewalks, crossings, planting, and street furniture.
10. Signage, lighting, utilities, and local set dressing.

The exact order can vary for a historically grown city or an existing surveyed site. Preserve the distinction between inferred procedural context and verified geographic/planning data.

### 11.8.2 Use road graphs and block geometry

Represent the road network as nodes and edges with attributes such as road class, width, direction, speed/importance where relevant, intersection type, and source. Derive block boundaries from the street network, then create parcels with frontage, depth, access, and shape constraints.

Do not force all blocks into rectangular grids. Historic street patterns, terrain-following roads, industrial grids, suburban loops, and planned boulevards require different growth rules.

### 11.8.3 Parcel-aware building generation

A building should respond to its parcel: frontage, depth, access, orientation, neighboring structures, topography, and designated use. Keep entrances connected to the public realm. Use courtyards, setbacks, service access, loading zones, and parking only where appropriate to the building type and project brief.

When the user supplies a real site, do not invent zoning, density, permitted uses, road widths, easements, or development rules. Distinguish user-provided facts, verified source data, and conceptual assumptions in both the visualization and its accompanying text.

### 11.8.4 Street-level context is part of the architecture

Include the elements that make a site legible at human scale: pavement, curbs, crossings, sidewalks, thresholds, street trees, lighting, drainage, signage, access, landscape edges, and neighboring building mass. Avoid overpopulating the street with decorative props that obscure access or circulation.

### 11.8.5 Preserve regional identity

Use local references for roof forms, facade proportions, shading, materials, street patterns, landscape, signage, and climate response. Do not apply a generic glass-tower city grammar to every location. If references are uncertain, use a neutral conceptual treatment and label it as illustrative rather than claiming regional authenticity.

## 11.9 Water systems: make the surface and the surrounding environment agree

Water must fit its environment. A still reflecting pool, flowing river, shallow coastal shelf, waterfall, and open ocean need different geometry, motion, optical behavior, and visual scale.

### 11.9.1 Choose a representation by water type

- Still pool: restrained surface normals, clear edge geometry, reflections, and depth cues.
- River: defined centerline, width profile, flow direction, banks, riverbed, and local variation.
- Ocean: layered directional waves, horizon treatment, and appropriate scale.
- Shallow water: visible bottom, depth-dependent color, refraction, and shoreline transition.
- Waterfall: falling sheets or ribbons, broken edges, mist, and impact turbulence.
- Fountain or splash: localized jets, droplets, ripples, and interaction states.

A single universal water shader is rarely the best solution for all of these cases.

### 11.9.2 Layer wave motion by scale

Combine a small number of coherent wave scales rather than adding many unrelated ripples. Large waves establish mass and direction; medium waves create surface movement; small waves and normal-map detail provide fine variation. Use Gerstner-style or directional wave models where their shape and motion are appropriate. Keep amplitudes and wavelengths consistent with the camera scale.

### 11.9.3 Respect water optics

Use Fresnel behavior so reflectivity changes with viewing angle. A common Schlick approximation is:

`F = F0 + (1 - F0) * (1 - dot(N, V))^5`

where `F0` is the reflectance at normal incidence, `N` is the surface normal, and `V` is the view direction. This is a practical approximation, not a complete physically accurate water model.

Also consider:
- Reflection and distortion quality.
- Refraction or a convincing approximation.
- Depth-dependent absorption and color.
- Roughness and normal variation.
- Turbidity and suspended material.
- Shoreline foam, splashes, and local disturbances.
- Caustics where the scene and performance justify them.

Avoid uniformly bright cyan water, mirror-perfect reflections, and excessive transparency when the environment does not support them.

### 11.9.4 River integration

A river system should coordinate the water mesh with its bed, width profile, flow direction, bank slope, rock/soil materials, vegetation, debris, and bridge or path crossings. The water must not visibly float above dry banks or disappear under abrupt terrain edges. Use the same flow and moisture fields to guide nearby materials and vegetation.

### 11.9.5 Choose renderer-specific implementations deliberately

Check the active renderer and version before selecting water implementations. For example, Three.js `WaterMesh` is designed for `WebGPURenderer`; the WebGL path uses the `Water` implementation. Do not mix renderer-specific examples or assume an addon works across both. When using a library water effect, inspect its actual capabilities and limitations before promising refraction, foam, depth absorption, or physically based behavior.

## 11.10 Sky, clouds, weather, and atmospheric depth

Atmosphere is not a decorative overlay. It establishes distance, climate, time, visibility, and mood.

### 11.10.1 Build the environmental lighting system as a whole

Coordinate:
- Sky or environment model.
- Sun or key directional light.
- Ambient or hemispherical contribution.
- Cloud cover and shadow softness.
- Fog or atmospheric perspective.
- Ground bounce and reflection environment.
- Interior/exterior exposure relationship.
- Time-of-day color and direction.

Create reusable environment presets rather than ad hoc independent values. Examples include soft studio, overcast daylight, warm afternoon, clear desert daylight, blue-hour exterior, night city, and deep interior. Tune each preset as a coherent system.

### 11.10.2 Select cloud representation based on camera and budget

Use the least expensive approach that satisfies the shot:
- Static or slowly changing sky/HDRI for distant clouds.
- Textured cards or layered geometry for stylized skies.
- Procedural cloud layers for broad coverage and controlled animation.
- Volumetric or ray-marched clouds only when close-up depth, lighting, and camera movement justify the cost.
- Pre-rendered or baked sequences for a fixed cinematic shot when interaction is unnecessary.

Clouds should not compete with the hero architecture or product. Avoid high-frequency animated noise that creates constant visual activity.

### 11.10.3 Use atmospheric perspective consistently

Distant objects generally lose contrast and fine detail. Apply fog or aerial perspective according to scene scale, weather, and visibility rather than using a uniform decorative haze. Ensure the sky, far terrain, city skyline, and distant objects converge naturally. Do not let fog hide missing geometry or conceal a bad horizon.

### 11.10.4 Weather must have environmental consequences

Rain should affect surfaces, reflections, visibility, and possibly runoff. Snow should accumulate where plausible and influence color and contrast. Wind should affect trees, loose material, and flags coherently. Dust should respond to terrain, distance, and wind. If the scene cannot support these connections, keep the weather subtle or static.

## 11.11 Environmental storytelling and evidence-based set dressing

An environment can communicate history and use without a long explanatory paragraph. Treat it as a narrative system: objects, wear, spatial arrangement, light, access, and changes in state can all convey meaning.

### 11.11.1 Give every visible detail a role

Classify environment details as:
- **Functional:** supports use, access, maintenance, safety, or operation.
- **Narrative:** implies history, occupancy, events, age, or change.
- **Compositional:** guides attention, frames a view, establishes scale, or balances a shot.

An object may serve more than one role, but every prominent detail should have a reason to exist. Random clutter is not storytelling.

### 11.11.2 Build stories through spatial relationships

Use meaningful relationships: a worn path to a secondary entrance, furniture oriented toward a view, a service door near equipment, shade trees near seating, objects grouped around a work area, or traces of maintenance. The arrangement should feel like a consequence of use, not a prop collection.

### 11.11.3 Design environmental states

A space may have states such as occupied/unoccupied, day/night, operational/maintenance, before/after, or configured/unconfigured. Reveal state changes through coherent object, lighting, and interface changes. Preserve object identity and avoid arbitrary rearrangement that breaks spatial understanding.

### 11.11.4 Apply storytelling to commercial and informational sites carefully

For a real development, hotel, building, or product, do not invent occupancy, furniture, facilities, landscaping, views, amenities, or surrounding context that could be mistaken for delivered facts. Distinguish:
- Existing and verified conditions.
- Under-construction or approved conditions.
- Proposed design intent.
- Illustrative staging and hypothetical future context.

A compelling visualization must not mislead the visitor about what exists or what is included.

## 11.12 Natural and built systems must share constraints

Do not generate terrain, roads, buildings, vegetation, and water as independent layers that happen to overlap. They must exchange spatial information.

Use shared site data such as elevation, slope, drainage, access, parcel boundaries, vegetation zones, viewsheds, exclusion areas, and utility corridors. Typical relationships include:
- Roads respond to terrain grade, drainage, and destination connectivity.
- Buildings respond to platform, slope, frontage, orientation, and access.
- Paths connect meaningful destinations and maintain plausible gradients.
- Vegetation respects structures, paths, maintenance zones, and visibility needs.
- Water follows the terrain and informs moisture and vegetation placement.
- Retaining structures respond to level changes rather than appearing as arbitrary decorative walls.
- Views and camera positions respect site boundaries and occlusion.

For a conceptual website experience, these can be simplified, but the visual result should remain internally consistent. For a real site, do not replace survey, engineering, geotechnical, drainage, or planning data with an aesthetic procedural guess.

## 11.13 Procedural tools should expose creative intent

Design procedural systems for the people using them. A control named `noise_frequency_03` exposes implementation detail; a control named `Facade bay spacing` exposes a meaningful design decision.

Use three levels of controls:
1. **Global:** footprint, building height, density, terrain scale, biome, water level, or overall style.
2. **Category:** facade rhythm, roof family, tree density, road hierarchy, water roughness, or material family.
3. **Technical:** mesh resolution, seed, tessellation, shader quality, iteration count, or simulation precision.

Keep technical controls available without making them the primary workflow. Provide presets as starting points, not as hidden fixed looks. Preserve manual overrides. Ensure generated results remain editable and reproducible.

### 11.13.1 Prefer modular, testable generator components

Each generator should declare:
- Inputs and required coordinate space.
- Output geometry and metadata.
- Parameters and valid ranges.
- Dependencies and cache behavior.
- Stable IDs and seed behavior.
- Validation and warning conditions.
- Performance cost and expected output scale.

Test modules independently before composing a large graph. Avoid one monolithic generator that is impossible to debug or extend.

## 11.14 Browser delivery pipeline for large environments

The source environment and browser runtime have different constraints. Preserve the authoring source at the quality needed for future editing, but create a deliberate runtime representation.

### 11.14.1 Use a hybrid production pipeline

A robust default pipeline is:
1. Reference research, site data, and blockout.
2. Author or procedurally generate high-quality source assets.
3. Validate architectural, ecological, and spatial logic.
4. Remove hidden, redundant, or nonessential geometry.
5. Separate static and dynamic elements.
6. Create LODs and simplified collision/picking representations.
7. Bake lighting, ambient occlusion, masks, or static details when appropriate.
8. Instance repeated assets.
9. Create optimized materials, texture atlases, and compressed textures.
10. Divide large environments into spatial cells or tiles.
11. Export web-ready assets and semantic metadata.
12. Load progressively and validate on target devices.

Do not assume all procedural work must run in the browser. Offline generation is generally better for expensive, repeatable, or artist-authored complexity. Browser-side generation is appropriate when visitors need to alter parameters, create a unique configuration, or explore data-driven options. Shaders are useful for controlled per-instance variation and material effects. A hybrid approach is often the best balance.

### 11.14.2 Bake static work; retain what must respond

Bake or precompute static lighting, AO, surface variation, distant detail, and fixed geometry when the camera and use case allow it. Keep geometry, materials, and logic dynamic only when visitors need to inspect, select, configure, animate, or edit them.

A property showcase may need selectable buildings and unit data but not fully dynamic furniture physics. A product viewer may need material swaps and part visibility but not procedural reconstruction of the entire object on every frame.

### 11.14.3 Instance repeated content intelligently

Use GPU instancing or a suitable scene-graph instancing system for repeated trees, rocks, windows, columns, lights, street furniture, and other repeated assets. Keep batches spatially coherent. A single giant batch can reduce draw calls but undermine frustum culling and make selection or updates harder.

Store per-instance attributes such as stable ID, transform, variation seed, category, and application data. Keep picking and semantic selection possible without turning every repeated object into a separate expensive draw call.

### 11.14.4 Spatial partitioning and streaming

Split environments into cells, tiles, or regions based on visibility, interaction, and likely camera travel. Each region should have a clear resource owner and lifecycle. Load nearby and visible content first, prefetch likely next regions conservatively, and unload distant detail when safe.

Avoid loading an entire city, campus, or terrain into one scene at startup. Keep a useful low-detail overview available while high-detail regions stream in.

### 11.14.5 LOD correctness

LOD should preserve the features that matter at the target viewing distance. Validate:
- Silhouette and massing.
- Material/color distribution.
- Shadows and major reflections.
- Recognizable landmarks.
- Object identity and selection behavior.
- Transition popping and temporal stability.

Do not optimize only polygon counts. Texture memory, overdraw, shader cost, draw calls, visibility, decode time, upload time, and interaction complexity may be the real bottleneck.

### 11.14.6 Preserve source data and masks

Keep terrain masks and semantic layers in a form that can drive runtime material blending, vegetation variation, edge transitions, and object placement. Preserve the association between source IDs and exported nodes/instances. A visually efficient runtime scene is still a poor deliverable if its important objects cannot be identified or updated.

## 11.15 Adaptive environment fidelity

Choose scene fidelity according to user intent, camera distance, device budget, and interaction mode.

| Experience mode | Expected fidelity | Runtime priorities |
|---|---|---|
| Marketing hero | High visual polish in a constrained camera | Stable frame pacing, art direction, fast first reveal |
| Guided architectural tour | High quality near the camera, simplified distant context | Camera continuity, visibility, predictable streaming |
| Product inspection | Accurate silhouette and material response | Precise picking, stable lighting, configuration correctness |
| Site/masterplan overview | Clear city/site structure and meaningful context | Large-scale streaming, legibility, semantic selection |
| Interactive planning | Reliable editable geometry and data | Deterministic state, constraints, undo/redo, validation |
| Technical inspection | Appropriate source fidelity and traceable data | Accuracy, metadata, measurement, provenance |

Do not use the same mesh density, texture quality, lighting strategy, and interaction complexity for every mode. A cinematic illustration and an engineering review are different products.

## 11.16 Environment production workflow

Use this sequence for a 3D website whose environment is a major part of the experience:

1. **Define the purpose:** what visitors should understand, inspect, compare, or feel.
2. **Establish truth status:** real survey/BIM/GIS data, verified photographs, proposed design, or illustrative concept.
3. **Study the site and references:** climate, terrain, surrounding context, architecture, landscape, and relevant cultural cues.
4. **Block the composition:** visitor path, camera positions, primary silhouettes, important views, and content overlays.
5. **Create the structural model:** terrain, roads, parcels, building massing, water, and major circulation.
6. **Build procedural systems:** modular architecture, terrain layers, ecological suitability, city grammar, and environmental states.
7. **Add authored landmarks:** signature buildings, foreground objects, major landscape features, and key story elements.
8. **Integrate systems:** ensure terrain, water, paths, buildings, planting, and lighting agree.
9. **Develop materials and lighting:** tune to climate, scale, camera, and brand direction.
10. **Add interaction:** selection, camera transitions, layer control, annotations, configuration, or data inspection.
11. **Prepare runtime assets:** LODs, instancing, baking, compression, partitioning, and streaming.
12. **Validate:** inspect from all intended cameras, devices, states, and failure conditions.

Do not reverse the order by generating large amounts of fine detail before composition and site logic are approved.

## 11.17 Procedural environment anti-patterns

Reject or revise these patterns:
- Uniform random forests with no biome logic, clustering, age structure, or clearings.
- Cities built from random roads and detached building boxes.
- Buildings whose openings, floors, entrances, and circulation do not align.
- Noise-only terrain without geological structure or a readable macro silhouette.
- Erosion that damages protected landmarks or ignores material differences.
- Water that floats above terrain, ignores river banks, or uses the same appearance in every environment.
- Generic animated clouds, fog, or weather that do not fit the camera or climate.
- Repeated architecture that ignores regional context and building function.
- Procedural generators with dozens of technical sliders but no meaningful design controls.
- Fully automatic systems that provide no artist override for important features.
- Procedural clutter that adds density without history, use, or composition.
- A giant unpartitioned environment that must load before the page becomes usable.
- One giant instance batch that prevents effective culling and updates.
- Baked detail that should be interactive, or dynamic detail that could have been baked.
- A visually convincing but factually misleading representation of a real property or project.

**Governing principle:** procedural systems should produce a coherent starting point and accelerate variation; human direction should determine the composition, identity, exceptions, and final quality.

# 12. Specialized spatial applications: BIM, GIS, and digital twins

Use this section only when the project needs engineering, geographic, or operational data. Do not impose this architecture on an ordinary brand website.

## 12.1 Preserve semantics as well as geometry

A spatial object may need a persistent ID, source ID, classification, hierarchy, properties, quantities, location, and external references. Keep this information in a data layer, not only in mesh names.

## 12.2 Choose formats according to purpose

- glTF/GLB: efficient web delivery of scene geometry, materials, and animation.
- IFC: structured BIM information and building relationships.
- CityGML/CityJSON: semantic urban models.
- 3D Tiles: hierarchical streaming of large spatial content.
- Terrain and imagery formats: geographic surface and context.
- SensorThings or other suitable APIs: observations and sensor data.
- 3D Gaussian splats: `KHR_gaussian_splatting` is ratified in the glTF registry; SOG (PlayCanvas) and SPZ are common compressed web formats. Compression proposals in glTF (SPZ, L-GSC) are still drafts, so check renderer and exporter support.
- glTF behaviour: `KHR_interactivity` is ratified (28 August 2026) for embedded behaviour graphs; `KHR_animation_pointer` is ratified for animating arbitrary properties. Check engine support before depending on either.
- WebXR: the WebXR Device API is a W3C Candidate Recommendation Draft (4 December 2026). visionOS Safari supports immersive WebXR without immersive AR.

These formats are complementary, not interchangeable. `3D Tiles 1.1` remains the approved OGC Community Standard; 3D Tiles 2.0 is a proposed work item (public comment opened July 2026), not an adopted standard.

## 12.3 Validate coordinate systems

Record units, axes, handedness, local origin, project CRS, vertical datum, map conversion, and transformations. Verify against multiple known control points. Maintain authoritative global coordinates and render with local coordinates near the active region when large-world precision requires it.

Never adjust a model by eye to hide a coordinate-system problem.

## 12.4 Keep semantic LOD separate from render LOD

A distant object may need simple geometry but still retain its identity and metadata. A detailed building may not need all its operational data loaded at once. Decouple visual detail from informational detail.

## 12.5 Digital twin accuracy

Do not call a static 3D model a connected digital twin without an appropriate connection to the physical asset and operational information. Distinguish conceptual, illustrative, design-development, coordinated, and verified/as-built representations.

## 12.6 Telemetry

Every observation should carry the correct asset identity, property, value, unit, observation time, receipt time where relevant, source, validity, and freshness. Distinguish live, delayed, stale, invalid, offline, and unknown states. Never display old data as live.

Use backend services to validate, normalize, aggregate, authorize, and distribute sensor data. Do not connect sensitive equipment directly to a public browser without appropriate security architecture. Separate read-only monitoring from operational control.

---

# 13. Interaction design and precision manipulation

## 13.1 Every major interaction needs four stages

1. Affordance: make it clear that something can be interacted with.
2. Action: accept a valid input.
3. Feedback: show the result immediately.
4. Recovery: support undo, reset, cancel, close, or return.

## 13.2 Define interaction modes

Separate inspection, manipulation, and configuration. Rotating a product to inspect it should not accidentally change its saved configuration. Communicate the active mode.

## 13.3 Picking and hit areas

Use raycasting or appropriate interaction APIs. Use simplified hit proxies for tiny or complex visual components. Register only intended interactive objects. Use layers or accelerated spatial queries when the scene is sufficiently complex.

## 13.4 Product inspection

Support selected components, clear highlighting, contextual information, camera focus, isolation, and reset. Preserve meaningful model hierarchy.

## 13.5 Exploded views

Use authored assembled and exploded transforms. Interpolate positions and use quaternion interpolation for rotations. Coordinate component timing and prevent confusing overlaps. Prefer deterministic animation over physics for explanatory exploded views.

## 13.6 Configurators

Maintain one authoritative configuration state. Derive rendered materials, visibility, price, availability, summary, and validation from it. Define compatibility rules and valid option combinations. Provide reset and comparison features when useful.

## 13.7 Precision manipulation

For planners and editors, provide:
- Translate, rotate, and scale controls where needed.
- Explicit local/world coordinate behavior.
- Grid, angle, surface, point, edge, and semantic snapping as appropriate.
- Capture/release hysteresis for magnetic snapping.
- Collision and placement validation.
- Direct numeric input.
- Semantic undo/redo commands.
- Clear selection and active-mode feedback.

Do not give a casual product visitor a professional-editor interface unless the task requires it.

## 13.8 Annotation systems

Use DOM overlays for essential readable content. Project world anchors into screen coordinates when needed. Manage camera changes, visibility, occlusion, safe areas, and label collisions. Prefer selected-object annotations over displaying every label at once.

## 13.9 State and data consistency

Use one source of truth for selected object, configuration, current chapter, and application state. The scene, interface, URL state where appropriate, data panels, and audio feedback must agree.

---

## 13.10 Separate the document model from the scene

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

# 14. Motion and simulation

## 14.1 Design a motion language

Define the intended weight, speed, elasticity, smoothness, anticipation, overshoot, and follow-through. Precision products, monumental architecture, organic forms, and playful experiences should not all move the same way.

## 14.2 Assign animation ownership

Every property must have one owner or one explicit composition function. For example:
- Camera during a cinematic timeline: experience timeline.
- User camera orbit: camera controller.
- Mechanical hinge: mechanism controller.
- Character bones: animation mixer and IK system.
- Rigid-body pose: physics engine.
- Surface shimmer: shader.

Never let multiple systems write competing values.

## 14.3 Use authored animation when predictability matters

Use keyframes and clips for cinematic sequences, product demonstrations, and repeated explanatory actions. Use state machines for valid transitions and interruption. Use blending and layering when multiple actions genuinely need to coexist.

## 14.4 Use procedural animation for responsive behavior

Use springs, damped motion, path following, secondary motion, and procedural deformation when behavior must react continuously to input or environment. Avoid applying random idle movement to every object.

## 14.5 Use inverse kinematics selectively

Use IK for reaching, foot placement, gaze, and target contact. Define joint limits and preferred bend directions. Validate the result at important camera angles. Combine authored motion with procedural corrections where appropriate.

## 14.6 Use physics only when physical interaction matters

Use fixed timesteps and render interpolation. Select appropriate dynamic, fixed, and kinematic bodies. Use simplified colliders where possible. Keep deterministic authored animation for predictable sequences. Do not simulate everything.

## 14.7 Soft bodies and GPU simulation

Use cloth, rope, soft-body, or GPU computation only when the interaction requires it. Use coarse simulation geometry with detailed visual geometry when appropriate. Keep GPU data on the GPU; avoid repeated readback. Build fallback behavior when the required backend is unavailable.

## 14.8 Timeline orchestration

Use a parent experience controller with semantic chapters and smaller sub-timelines. Coordinate camera, objects, DOM, materials, and sound. Make important presentation states seekable and reproducible. Physics simulations may need stored state or a deterministic replay path to support reproducible testing.

---

## 14.9 Retargeting, root motion, and constraint animation

- Retargeting moves a clip from one skeleton to another (for example `SkeletonUtils.retargetClip`). Check foot contact, sliding, wrist twist, and hip height, and declare one locomotion owner (root motion or in-place).
- Verlet integration (x' = x + (x − x_prev) + a·dt²) suits ropes, cloth, hair, and secondary motion when paired with a constraint solver. Damping comes from velocity damping, not from clamping positions alone.
- Reuse clips with independent playback by cloning the skinned hierarchy, and stop actions before uncaching clips to avoid leaks.
- Probe the running app for animated joint counts, update cost, skinned vertex counts, morph targets, and physics step time before adding more simulation.

# 15. Sound and audiovisual direction

Sound is optional and must never be required to understand the website.

Possible categories:
- Ambient sound.
- Interaction feedback.
- Object/mechanical sound.
- Spatial audio.
- Narration.

Create a coherent sound identity and audio buses. Respect browser activation rules. Do not autoplay music or ambience by default. Provide independent controls and a clear mute option. Synchronize sound to meaningful animation events, not arbitrary delays. Suspend or release audio resources when no longer needed.

Use positional audio only when spatial location contributes to the experience. Test headphones, speakers, and mono output. Keep sound subordinate to reading and navigation.

---

# 16. Responsive design and performance

## 16.1 Treat responsive 3D as art direction

Do not merely shrink desktop. Adapt camera, composition, model framing, text placement, object visibility, controls, and sometimes scene content for narrow viewports.

## 16.2 Respond to actual canvas size

Observe the canvas container, not just `window.innerWidth`. Update renderer size, camera aspect, projection, render targets, annotations, and pointer mapping when dimensions change. Avoid reconstructing the entire scene unnecessarily.

## 16.3 Control pixel ratio

High device pixel ratios can multiply pixel work. Set a sensible maximum, measure on target devices, and consider adaptive resolution. Do not assume full native device pixel ratio is always appropriate.

## 16.4 Adaptive quality

Define quality levels for:
- Resolution.
- Shadow quality.
- Post-processing.
- Geometry LOD.
- Texture resolution.
- Particle count and size.
- Fog and volumetric effects.
- Animation and simulation detail.

Adapt based on sustained measurements, not one slow frame. Avoid rapid quality oscillation. Provide user preferences where useful.

## 16.5 Profile the real bottleneck

Measure:
- Draw calls.
- Triangles and vertices.
- Geometry and texture memory.
- Render target size and count.
- Shader cost.
- Shadow cost.
- Particle overdraw.
- CPU animation and physics time.
- Network transfer and decoding.
- Frame time and input responsiveness.

Use diagnostics such as renderer statistics and browser performance tools. Treat individual metrics as clues, not proof of the cause.

## 16.6 Performance strategy

Optimize in this order when appropriate:
1. Remove unnecessary scene content and work.
2. Avoid rendering invisible or off-screen scenes.
3. Reduce expensive full-screen passes and overdraw.
4. Reuse geometry, materials, and textures.
5. Use instancing for repeated objects.
6. Apply LOD and spatial culling.
7. Compress assets based on measured delivery bottlenecks.
8. Control render resolution and shadow complexity.
9. Simplify shaders and simulation.
10. Re-test visual quality after each optimization.

Do not optimize solely for a single desktop screenshot. Test actual target hardware and browsers.

---

## 16.7 Measure against current thresholds

Platform facts checked on 23 December 2026 (sources in `references/platform-state-2026.md`):

- Core Web Vitals, good at the 75th percentile on mobile and desktop: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. No threshold change was announced for 2026.
- Lighthouse guidance: aim for total page transfer under 1,600 KiB and treat 5,000 KiB as a red flag. A 3D page gets no special allowance; defer the renderer and model and show a poster or fallback first.
- Khronos 3D Commerce targets for one product model: at most 3 MB, 150,000 triangles for mobile AR/catalogue, 250,000 triangles for desktop view, and under 20 draw calls for the mobile target.
- Use KTX2/Basis textures for the 3D renderer where supported; use AVIF or WebP for page images and posters.
- Rough Gaussian splat budgets from Spark: 1–2 million on Android, 1–3 million on iPhone, 1–5 million on computers. These are starting points; profile the real scene.

# 17. Accessibility, resilience, and usability

## 17.1 Keep essential content in semantic HTML

Important text, navigation, specifications, labels, prices, forms, and business information must not exist only inside a 3D scene.

## 17.2 Keyboard and alternative input

Provide keyboard access, visible focus, labeled controls, and alternatives to drag-only interactions. A product rotation should have buttons or other alternatives. A spatial selection should have an accessible list or equivalent controls when practical.

## 17.3 Reduced motion

Respect `prefers-reduced-motion` and provide an equivalent reduced-motion experience. Reduce or remove unnecessary camera travel, parallax, ambient loops, and large transitions while preserving content, navigation, and essential interaction.

## 17.4 Pointer and touch behavior

Do not require hover. Make touch targets usable. Avoid conflicting page scrolling and scene manipulation. Provide clear gesture instructions and alternative controls.

## 17.5 Failure and fallback

The website must remain useful when:
- WebGL/WebGPU is unavailable.
- A model fails to load.
- A texture or external service fails.
- The GPU context is lost.
- The browser tab is backgrounded.
- A user disables motion or sound.
- Network connectivity is slow.

Provide meaningful static imagery or simpler content, not a blank canvas or endless loader.

## 17.6 Forms and business functionality

Validate fields, show clear errors, preserve user input where sensible, and provide success/failure feedback. Do not fake successful submissions, authentication, checkout, or database operations. Clearly identify demo-only behavior.

---

## 17.7 Accessibility conformance targets (December 2026)

- WCAG 2.2 (W3C Recommendation, 12 December 2024) is the current conformance target. WCAG 3.0 is still a Working Draft (10 September 2026).
- The European Accessibility Act (Directive (EU) 2019/882) applies from 28 June 2025 to covered consumer services, for example e-commerce, consumer banking, electronic communications, access to audiovisual media services, and specified passenger-transport services. It is not a blanket rule for every website; microenterprises providing services and some other cases are excluded.
- The Directive asks for services that are perceivable, operable, understandable, and robust. EN 301 549 v3.2.1 is the harmonised standard listed by the European Commission (23 November 2026). Version 4.1.1 (published September 2026) adopts WCAG 2.2 but is not yet cited as harmonised.
- National law and enforcement differ. State the conformance target you tested against in the delivery note. This skill gives engineering guidance, not legal advice.

# 18. Security, data integrity, and maintainability

- Never expose private API keys, privileged tokens, or secrets in browser code.
- Validate external and user-supplied data.
- Use server-side authorization for private information and operational commands.
- Separate read-only visualization from physical control.
- Avoid unsafe HTML insertion and untrusted script execution.
- Respect asset and font licenses.
- Track source and version for external models and datasets.
- Keep configuration and business data separate from render components.
- Use stable object identifiers.
- Document major dependencies and compatibility decisions.
- Avoid unnecessary global mutable state.
- Clean up event listeners, observers, timers, animation loops, GPU resources, and audio resources.

---

# 19. Mandatory implementation workflow

Follow this sequence unless the project is very small. If the user explicitly requests a fast prototype, preserve the same logic but compress the documentation and validation.

## Phase 1 — Brief and project classification

1. Understand the subject, audience, objective, content, constraints, and main visitor action.
2. Classify the project type.
3. Identify where 3D helps and where it does not.
4. Record assumptions and missing facts.
5. Determine the target browsers and devices.

**Gate:** the project goal and primary experience are understandable.

## Phase 2 — Research and creative direction

1. Assess existing brand assets and decide the identity assignment (apply, extend, flex, create, or project art direction).
2. Gather targeted references, including one or two from outside the immediate category; extract principles, not appearances.
2. Develop distinct visual territories when needed.
3. Select the direction based on relevance and clarity, not spectacle.
4. Write the metaphor and check it against the rejection test; record the creative decision and rejected alternatives.
5. Create the art-direction sheet, design tokens, and (when relevant) the brand specification with fixed, flexed, and free elements.
6. Define a short anti-pattern list specific to this project.

**Gate:** someone can describe the intended visual world and why it fits the subject.

## Phase 3 — Information and experience design

1. Map pages and sections.
2. Define visitor questions and desired actions.
3. Design navigation and interaction states.
4. Create a shot list and scene/chapter map if using 3D.
5. Decide which content is HTML, image, video, 2D visualization, or 3D.

**Gate:** the experience is understandable without implementation details.

## Phase 4 — Technical plan

1. Select framework and renderer.
2. Define scene and data architecture.
3. Define asset requirements and IDs.
4. Define animation ownership and state transitions.
5. Define responsive and quality paths.
6. Define loading, error, and fallback states.
7. Define performance and accessibility requirements.

**Gate:** the architecture is no more complex than necessary and covers the real requirements.

## Phase 5 — Build a vertical slice

Implement one representative end-to-end slice before building everything:
- Real typography and layout.
- One meaningful content section.
- One representative 3D asset or visual.
- One important interaction.
- One responsive behavior.
- One loading/fallback state.

Test this slice in the browser. Use it to validate the visual direction and technical feasibility.

**Gate:** the central idea works in a real browser and is worth extending.

## Phase 6 — Full implementation

1. Build reusable components and page structure.
2. Integrate approved assets.
3. Implement interactions and application state.
4. Add animation and audiovisual choreography.
5. Add progressive loading and scene management.
6. Build responsive compositions and quality settings.
7. Integrate data and real business functionality.

## Phase 7 — Browser-based review and refinement

Use the actual browser when available. Capture the initial view, intermediate sections, final sections, and important interaction states. Test desktop, tablet, and mobile. Inspect errors, network failures, and performance. Test behaviour journeys, not only element presence; keep screenshot states deterministic; combine automated accessibility checks with manual keyboard, focus, reduced-motion, and screen-reader checks.

For every review iteration:
1. Identify the most damaging defect.
2. State a concrete hypothesis for fixing it.
3. Change the smallest relevant set of things.
4. Capture and compare again.
5. Keep or revert the change.

Do not make many unrelated changes at once. Prioritize structural and visual defects before decorative refinements.

## Phase 8 — Final validation

Run the quality gates in Section 20. Verify that the result is functional, responsive, accessible, visually coherent, and recoverable.

## Phase 9 — Delivery

Provide:
- The finished files or deployed result.
- A concise description of what is implemented.
- How to run it.
- Important dependencies and setup steps.
- Any required configuration or API keys, without exposing secrets.
- Known limitations or incomplete functionality.
- A short list of meaningful next improvements, if appropriate.

Be honest about what has and has not been tested.

---

# 20. Quality gates and evaluation

A website is not ready because the code compiles. Evaluate these dimensions separately.

## 20.1 Visual and experience scorecard

Use this as an internal review rubric. Scores are judgment aids, not objective measurements.

| Dimension | Weight | Review question |
|---|---:|---|
| Subject relevance and originality | 15 | Does it feel made for this specific subject? |
| Art direction and coherence | 15 | Do typography, imagery, materials, layout, and motion belong together? |
| Composition and hierarchy | 15 | Is attention directed clearly? |
| Content and communication | 10 | Does the visitor understand what matters? |
| 3D quality and integration | 15 | Does 3D genuinely improve the experience? |
| Interaction and motion | 10 | Are actions meaningful, clear, and well executed? |
| Responsive design and accessibility | 10 | Does it work across devices and input methods? |
| Engineering and performance | 10 | Is it reliable, maintainable, and appropriately optimized? |

If a category is not relevant, redistribute its weight rather than pretending it applies.

## 20.2 Critical acceptance checklist

### Creative
- [ ] The concept is specific to the subject.
- [ ] The visual identity is coherent and distinctive.
- [ ] There is a recognizable hierarchy and visual focal point.
- [ ] The design avoids decorative effects without purpose.
- [ ] Content is accurate or clearly identified as placeholder.

### Layout and content
- [ ] The initial viewport communicates the offer.
- [ ] Navigation and hierarchy are understandable.
- [ ] Every major section has a purpose.
- [ ] Important information is available without 3D interaction.
- [ ] Real content has been checked for wrapping and density.

### Procedural environments and architectural scenes
- [ ] Terrain has a coherent macro silhouette before small surface detail is added.
- [ ] Terrain masks, geological layers, and erosion outputs are used consistently where relevant.
- [ ] Vegetation reflects suitable zones, clustering, scale, and human/site constraints.
- [ ] Roads, parcels, buildings, paths, water, and planting share compatible spatial constraints.
- [ ] Procedural architecture has a readable grammar, aligned openings, plausible floor logic, and manual overrides for landmarks.
- [ ] Water type, flow, banks, depth cues, and surrounding materials agree.
- [ ] Atmosphere, clouds, lighting, and weather support the site and intended camera.
- [ ] Environmental details have a functional, narrative, or compositional purpose.
- [ ] Real-world facts are separated from proposed or illustrative content.
- [ ] Large environments are partitioned, streamed, instanced, and LOD-tested.
- [ ] LOD changes preserve important silhouettes, material masses, object identity, and selection behavior.
- [ ] Procedural controls expose meaningful design decisions and support artist overrides.

### Identity, composition, and meaning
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

### 3D and assets
- [ ] Models have correct scale, orientation, and camera framing.
- [ ] Materials respond appropriately to light.
- [ ] Lighting establishes the intended hierarchy.
- [ ] Geometry, normals, textures, and hierarchy are valid.
- [ ] Models load and render correctly in the target browser.
- [ ] 3D is used where it adds value.

### Interaction and motion
- [ ] Every visible control works.
- [ ] Hover, focus, selected, active, loading, and error states are considered.
- [ ] Interactions provide feedback and recovery.
- [ ] Camera controls are constrained sensibly.
- [ ] Scroll animation is reversible and interruptible.
- [ ] No competing systems write to the same transform.
- [ ] Motion has a consistent character and hierarchy.

### Responsive and accessibility
- [ ] Desktop, tablet, and mobile layouts are reviewed.
- [ ] Mobile camera composition is deliberate.
- [ ] Touch and keyboard alternatives exist where needed.
- [ ] Focus is visible and controls are labeled.
- [ ] Reduced-motion behavior is tested.
- [ ] Text remains readable and content does not overlap.

### Performance and reliability
- [ ] Initial content appears before optional 3D detail.
- [ ] Loading states reflect real readiness.
- [ ] No unnecessary continuous rendering remains.
- [ ] GPU and network costs have been measured.
- [ ] Assets are compressed or simplified where appropriate.
- [ ] Failure states and context-loss behavior are considered.
- [ ] Resource cleanup is implemented.
- [ ] No critical console or runtime errors remain.

### Functional integrity
- [ ] Links navigate to valid destinations.
- [ ] Forms validate and respond honestly.
- [ ] No fake submission, authentication, payment, or external data success is claimed.
- [ ] Application state remains consistent between DOM and 3D.
- [ ] Key user journeys have been tested from beginning to end.

## 20.3 Critical defects block delivery

Do not compensate for a critical failure with a high visual score. Broken navigation, inaccessible essential content, incorrect factual spatial data, nonfunctional primary interactions, severe layout breakage, and unreliable forms must be corrected or clearly disclosed.

---

# 21. How the AI should work while building

## 21.1 Use a short plan for substantial tasks

For multi-step work, briefly communicate the chosen approach and major assumptions. Do not narrate every trivial action. Keep the user informed with tangible results rather than generic progress statements.

## 21.2 Prefer finished vertical slices over speculative architecture

Build a functioning representative slice early. Verify it before expanding the system. Do not create a large framework before proving that the actual experience works.

## 21.3 Use screenshots as evidence, not as the only test

Screenshots reveal composition, clipping, and visual hierarchy. They do not prove that interactions, keyboard navigation, forms, loading, or performance work. Combine visual inspection with functional and technical tests.

## 21.4 Do not fake completeness

Never claim that a feature is working if it is only a visual mockup. Never claim that a 3D model is physically accurate unless that has been validated. Never claim a real backend, database, checkout, or API integration exists when the implementation is only local demonstration logic.

## 21.5 Explain important tradeoffs

When the chosen approach has a meaningful limitation, explain it and provide the most practical alternative. Avoid burdening the user with irrelevant implementation details.

## 21.6 Preserve project context

When continuing an existing codebase, inspect its structure, dependencies, patterns, and existing design before replacing anything. Extend working systems rather than rewriting them without reason.

---

## 21.7 Work as a production partner

- Treat the roles of creative director, UX designer, technical architect, 3D artist, motion designer, developer, QA, and visual reviewer as responsibilities in one workflow.
- Pass explicit decision gates: requirements understood → concept relevant → experience flows make sense → architecture fits → prototype works in a browser → content and function complete → critical defects resolved → reviewed on target conditions.
- State hypotheses, not wishes. "The hero feels generic because the product occupies too little of the composition" leads to a testable change.
- Classify feedback before acting: functional defect, technical defect, visual defect, usability defect, creative preference, content defect. Fix functional defects instead of debating them.
- Base visual critique on four evidence layers: screenshots, DOM/structure, behaviour, and technical traces. Report defects as finding, impact, evidence, correction, validation; fix critical and high priority first.
- A test-repair agent that makes a failing test pass does not prove the application is correct. Check whether the test, the selector, or the expectation was wrong before changing either.

# 22. Reference library

Use official documentation as the default source for implementation details. Check current versions, compatibility, and support at the time of implementation. These links are starting points, not a claim that every feature is supported on every device.

## Core 3D and rendering
- Three.js documentation: https://threejs.org/docs/
- Three.js manual: https://threejs.org/manual/
- Three.js WebGPU renderer: https://threejs.org/manual/pages/webgpurenderer.html
- Three.js WebGPU post-processing: https://threejs.org/manual/pages/webgpu-postprocessing.html
- React Three Fiber: https://r3f.docs.pmnd.rs/
- R3F hooks: https://r3f.docs.pmnd.rs/api/hooks
- Khronos glTF registry: https://registry.khronos.org/glTF/
- glTF 2.0 specification: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html

## Animation and interaction
- Three.js animation system: https://threejs.org/docs/#api/en/animation/AnimationMixer
- Three.js TransformControls: https://threejs.org/docs/#examples/en/controls/TransformControls
- Three.js Raycaster: https://threejs.org/docs/#api/en/core/Raycaster
- GSAP: https://gsap.com/docs/v3/
- GSAP ScrollTrigger: https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- Rapier physics: https://rapier.rs/docs/
- three-mesh-bvh: https://github.com/gkjohnson/three-mesh-bvh

## Web platform and quality
- MDN WebGPU: https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API
- MDN Web Audio API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API
- MDN Intersection Observer: https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Playwright visual comparisons: https://playwright.dev/docs/test-snapshots
- Chrome performance guidance: https://developer.chrome.com/docs/devtools/performance

## Spatial data and engineering
- OGC 3D Tiles: https://www.ogc.org/standards/3dtiles/
- OGC 3D Tiles specification: https://docs.ogc.org/cs/22-025r4/22-025r4.html
- buildingSMART IFC: https://www.buildingsmart.org/standards/bsi-standards/industry-foundation-classes/
- buildingSMART IDS: https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/
- OGC CityGML: https://www.ogc.org/standards/citygml/
- OGC SensorThings: https://www.ogc.org/standards/sensorthings/
- Cesium documentation: https://cesium.com/learn/cesiumjs/ref-doc/

## Procedural environments and world building
- SideFX: Making the Procedural Buildings of THE FINALS: https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/
- SideFX Houdini heightfields and terrain: https://www.sidefx.com/docs/houdini/heightfields/
- SideFX terrain erosion: https://www.sidefx.com/docs/houdini/heightfields/erosion.html
- SideFX terrain scattering: https://www.sidefx.com/docs/houdini/heightfields/scattersop.html
- Blender Geometry Nodes: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/
- Blender Instance on Points: https://docs.blender.org/manual/en/5.0/modeling/geometry_nodes/instances/instance_on_points.html
- Three.js InstancedMesh: https://threejs.org/docs/pages/InstancedMesh.html
- Three.js WaterMesh (WebGPU): https://threejs.org/docs/pages/WaterMesh.html
- Three.js WebGL water example: https://threejs.org/examples/?q=water
- GDC: What Happened Here? Environmental Storytelling: https://www.gdcvault.com/play/1012647/What-Happened-Here-Environmental

## Creative, identity, and interaction references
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

## Platform and standards status (checked 23 December 2026)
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

## Asset toolchain and environment generation (checked 23 December 2026)
- glTF Transform CLI: https://gltf-transform.dev/cli
- Khronos glTF-Validator: https://github.khronos.org/glTF-Validator
- Khronos KTX-Software tools (`ktx create`): https://github.com/KhronosGroup/KTX-Software/blob/main/tools/ktxtools_mainpage.md
- Three.js KTX2Loader: https://threejs.org/docs/pages/KTX2Loader.html
- PlayCanvas SplatTransform CLI: https://developer.playcanvas.com/user-manual/splat-transform/cli-reference
- SOG format specification: https://developer.playcanvas.com/user-manual/gaussian-splatting/formats/sog
- Niantic SPZ: https://github.com/nianticlabs/spz
- Poly Haven licence (CC0): https://polyhaven.com/license
- ambientCG licence (CC0): https://docs.ambientcg.com/license
- Sketchfab licences: https://sketchfab.com/licenses
- World Labs Marble export specs: https://docs.worldlabs.ai/marble/export/specs
- Blockade Labs Skybox AI export types: https://docs.blockadelabs.com/api/skybox-exports.html
- Tencent HY-World 2.0: https://github.com/Tencent-Hunyuan/HY-World-2.0
- Google Genie API docs: https://aistudio.google.com/docs/models/genie-4
- Three.js migration guide (r170–r188): https://github.com/mrdoob/three.js/wiki/Migration-Guide

## Research and design
- D3: https://d3js.org/
- Figma design systems: https://www.figma.com/resource-library/design-systems/

---

# 23. Final governing rule

Before adding a visual effect, framework, animation, model, or interaction, ask:

1. What purpose does it serve?
2. Why is it appropriate for this subject?
3. Does it improve understanding, usability, identity, or emotional impact?
4. Is there a simpler solution that achieves the same result?
5. Can it be implemented responsively and accessibly?
6. Can it be measured, tested, and maintained?

If it has no meaningful purpose, do not add it.

**The finished website should feel intentional in its smallest details and coherent as a complete experience. Make the right thing, not the most complicated thing.**

---

Version 2.3 adds rendering correctness and recovery practices for Three.js r170–r188 (section 9.5, pass-chain rules in 9.3) and an asset delivery toolchain reference, both checked on 23 December 2026. Version 2.2 adds checked platform facts (23 December 2026) and does not change the v2.1 research content. Version 2.1 extends v2.0 with research sections 150–207 (interaction systems, editors, creative direction, composition, brand identity, and generative visual systems). See `CHANGELOG.md`.
