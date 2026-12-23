# Creative direction, composition, and critique (reference)

Load this file when choosing a concept, defending a design decision, reviewing a finished page, or running a design iteration. Summarizes research sections 153–154, 162–179, and 200–201.

## 1. Originality that has value

- Evaluate novelty, value, and surprise separately (Grace, Maher, Fisher, Brady). A template is low novelty; a random experiment is low value. Target meaningful novelty: unfamiliar in form, understandable in purpose.
- Creative-intention test: what is the design communicating, why this form, why this behaviour, what connects the elements, does the visitor receive the meaning, could another implementation communicate it better?
- Concept before effects. Dark background + neon lines + particles + spinning sphere is a convention bundle, not a concept. Start from the subject and write 3–6 candidate concepts with their visual interpretation (precision instrument, industrial ecosystem, engineering laboratory, kinetic mechanism, technical archive, living infrastructure …).
- Borrow principles, not appearances, from other domains (museum exhibition, geological study, cartography, laboratory, architecture magazine, mechanical instrument).

## 2. Visual metaphor

- A theme is an aesthetic category (futuristic, minimal, industrial, luxury). A metaphor sets a conceptual relationship that governs composition, geometry, typography, interaction, and motion.
- Translate the metaphor across five dimensions (example: materials company as a material laboratory → specimen-like composition; sample and cross-section geometry; technical labels plus editorial headings; inspect, rotate, compare, magnify; controlled demonstration-like motion).
- Use it consistently but selectively; ordinary interface controls stay familiar. Rejection test: relates to the subject; clarifies information; supports the whole site; suggests original interactions; depth beyond colour; recognisable without explanation; works on mobile; creates a recognisable identity.

## 3. Controlled creative exploration

- Distinguish parametric (change parameters), algorithmic (rule procedure), generative (multiple candidates), optimization (search against objectives).
- Design genome: a structured record of genuine decisions (concept, composition, spatial, material, interaction, motion) with bounded options and known effects — not random sliders.
- Stage 1 defines objectives, audience, criteria, constraints; stage 2 explores candidates and checks relevance, composition, usability, feasibility, distinctiveness, cost.
- Generate independent territories (e.g. editorial, spatial model, design laboratory, cinematic), never four colour variants of one hero. Shape grammars (bays → bay types → repetition/variation → material rules → validate proportions) produce families with shared logic.
- Avoid infinite variation: a few radical directions → pick principles → vary within them → reject invalid → evaluate → refine the strongest → stop when returns diminish.

## 4. Multi-objective selection

- Objectives: relevance, originality, clarity, experience, accessibility, performance, responsiveness, consistency. Do not collapse them into one score.
- Use Pareto thinking: drop dominated candidates, compare trade-offs, choose by project priorities, keep non-dominated alternatives.
- Hard constraints (CTA works, mobile support, content accessible, model displays, configuration valid, dimensions accurate) are never traded for visual novelty. Soft preferences (more cinematic, more detail, more expressive motion, more unusual navigation) can be.
- Illustrative weights for a creative site: relevance 20, originality 20, clarity 15, visual quality 15, usability 10, performance 10, accessibility 5, consistency 5. Adjust for the project; enterprise work weights usability, accessibility, reliability higher.
- Separate technical validation (measurements and tests) from artistic judgment (composition, tone). Never turn an impression into a fact.

## 5. Composition and visual psychology

- Five principles: scale, visual hierarchy, balance, contrast, Gestalt. Aim for primary, secondary, tertiary focus; do not make everything big, bright, and animated.
- Balance is visual weight, not symmetry: size, contrast, brightness, detail, position, silhouette, movement, saturation, perceived density. Symmetrical reads stable; asymmetrical reads energetic and editorial. Use negative space and one balancing element rather than centring everything.
- Gestalt: proximity (can overpower other cues; on small screens change grouping, not only spacing), similarity, continuity, closure, figure-ground, common region, symmetry/order. Group labels by subsystem, share colours, highlight only the selected group.
- Figure-ground: if the subject merges with the background, try camera angle, separation, rim light, less background detail, roughness/brightness tuning, or depth haze before adding a glowing outline.
- 3D composition: screen-space area matters more than polygon count (allocate detail by screen size, silhouette, proximity, interaction relevance, contrast, narrative importance). Keep the focal hierarchy valid during camera motion. Use only relevant depth cues: occlusion, perspective, relative scale, atmospheric perspective, texture gradients, motion parallax, focus.
- Compose the silhouette before the material: check the subject in flat colour without background texture or post-processing.
- Lighting hierarchy: key → fill → rim/edge → environment → accent. Background elements must not outshine the hero.

## 6. Attention and affordance

- Visual search runs guess → scan → confirm (2025 GUI eye-tracking study, 900 screens, 84 participants, 10,282 trials). Give an expectation point (model or index), scan cues (hover, labels), and confirmation (highlight plus name and information).
- Make interactive elements distinguishable from decoration with subtle hover, selection feedback, markers, contextual labels, consistent cursors, a visible mode, and short instructions. Selection state needs more than a tiny colour change.
- Distinctive category cues reduce search ambiguity. Give visitors a recognisable entry point and discoverable navigation; a cinematic intro must not hide basic navigation.
- Measure search effort: time to first meaningful interaction, time to locate a target, misclick rate, repeated attempts, abandonment, recovery frequency, task completion. Results depend on task and audience.

## 7. Typography as a composition tool

- Roles: display, primary heading, section heading, body, small label, technical annotation, caption, navigation. Use size, weight, and colour for hierarchy; limit typefaces and avoid unreadable weights.
- Typography can be geometry (oversized numerals, condensed headlines, asymmetric placement, cropped forms, vertical type, aligned to architecture, interacting with a silhouette) only when it reinforces hierarchy.
- Line length: about 45–90 characters, ~66 for long passages (USWDS); 60–100 in some systems — treat as a contextual variable. Fluid `clamp()` does not solve text length, line breaks, Arabic/RTL, space beside the 3D subject, or user text scaling.
- Modes: HTML typography for information, spatial labels for objects, 3D typography for sculptural lettering. Never put all text inside the 3D scene.
- Test Arabic/RTL with real content: shaping, ligatures, numerals, mixed text, navigation direction, alignment, wrapping, punctuation, component order, responsive headline breaks.
- Check: main headline desktop and mobile, long text, labels over 3D, button/control labels, mixed-language sections, enlarged zoom, extreme typographic sections.

## 8. Review system

1. Describe the first-viewport hierarchy in one sentence (dominant subject, heading, text–image relation, primary action, balance, strongest secondary element). If you cannot, revise.
2. Grayscale test: hierarchy must survive without colour.
3. Silhouette test: flat colour, no background texture, no post-processing.
4. Blur/thumbnail test: subject clear, eye knows where to go, sections distinguishable, message readable.
5. Visual rhythm: vary section compositions (cinematic hero → quiet editorial → product detail → technical diagram → asymmetric image → interactive 3D → minimal close) inside one identity.
6. Weighted review aid: visual hierarchy 15, composition/balance 15, subject relevance 15, 3D silhouette/readability 10, typography 10, visual rhythm 10, interaction clarity 10, material/lighting 10, restraint/originality 5. Use it to locate weaknesses, not to replace a written diagnosis.

## 9. Evidence-based critique and iteration

- Evidence layers: visual (screenshots), structural (DOM, semantics, responsive CSS), behavioural (interactions, resize, interruption), technical (console, network, performance, accessibility). Do not judge from one layer.
- Automated screenshot preference models (for example UIClip, UIST 2024) are supporting evidence only: they do not measure spatial coherence, material authenticity, camera work, narrative, or business effect, and they can penalise appropriate originality. Visual similarity does not prove correct DOM, accessibility, or responsiveness.
- Defect report format: section → finding (specific, measured) → impact → evidence → recommended correction → validation. Priority: critical (blocks use), high (damages the concept), medium (clarity or polish), low (minor).
- Iteration log: problem, change, reason, viewport/state tested, result, kept or reverted. Preserve known-good versions and alternative branches; run one hypothesis at a time.
- Reject a design when it could belong to almost any business, the metaphor explains nothing, complexity adds no value, effects hide weak composition, 3D is irrelevant, identity is incoherent, hierarchy is absent, it works only in one screenshot, it is unreliable, or it blocks essential information. Fix the underlying decision, not the surface.
- Stopping condition: critical function works, essential content complete, main visual defects resolved, interactions tested, responsive validated, accessibility addressed, performance acceptable, further changes give diminishing returns.

## 10. Learning from references and case studies

- Reverse-engineer in seven layers: concept, identity, composition, content, interaction, motion, technology. Convert technique to principle, then principle to your subject; record what not to copy.
- Compare 3–5 unrelated references on the same challenge; build a reference matrix (concept to learn, technique to study, what not to copy).
- Case lessons: one strong idea can organise an entire site and restraint matters (Immersive Garden); derive identity from the real subject (ERA Residential); physical and digital craft can mix (KidSuper World); a world interface must organise real information (UltraSuperCity); let content shape composition and give transitions continuity (MERSI); a site can demonstrate a creative company's own capability (Cosmos Studio); one brand can use several layouts for different content types (Mat Voyce); narrative worlds need rich source material (Pendragon Cycle).
