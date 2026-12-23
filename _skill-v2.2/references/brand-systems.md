# Brand and identity systems (reference)

Load this file when a project has an existing brand, needs a flexible or generative identity, or must stay recognisable across sections, media, and motion. Summarizes research sections 196–206.

## 1. Decide what the project needs

Five different assignments: apply an existing identity correctly; extend an existing identity for digital; build a flexible identity system; create a new identity; design a project-specific art direction alongside an existing brand.

Inspect logos and variants, typography, colours, photography, illustration, motifs, motion assets, guidelines, the live site and social channels, and usage restrictions. Name what is missing, outdated, unsuitable for digital, or already working.

| Situation | Response |
|---|---|
| Strong established brand | Preserve identity, improve digital application |
| Inconsistent digital presence | Establish stronger website-specific rules |
| Several content categories | Introduce controlled flexibility |
| No recognisable elements | Develop a distinctive identity |
| Highly traditional brand | Careful evolution, not radical redesign |
| Creative project or campaign | Project-specific visual expression |

Never replace a recognisable logo because a newly generated one looks attractive.

Maturity check (weak → mature): logo system (one unsuitable asset → approved responsive variants); typography (unclear hierarchy → defined roles); colour (arbitrary → controlled relationships); graphics (none → recognisable grammar); motion (inconsistent → defined identity); components (one-off styling → reusable rules); flexibility (no strategy → fixed, flexed, free); documentation (informal → executable guidelines).

## 2. Fixed, flexed, free

A three-tier model (JKR; discussed by Studio Koseda and Snøhetta Design):

- **Fixed:** preserves recognition — core logo, wordmark, primary colours, typefaces, proportions, clear space.
- **Flexed:** varies inside rules — secondary palettes, illustration, patterns, grid arrangements, section compositions, image treatments.
- **Free:** guided by principles rather than templates — campaigns, experimental presentations, event graphics, installations.

Too rigid cannot adapt; too flexible fragments recognition. Define the fixed layer before generating variations. Flexibility must answer a real design problem, not exist as an experiment.

Examples worth learning from: ISO (Studio.Build) built a dynamic wordmark from custom glyphs on 3×3, 6×6, and 12×12 grids so the identity expresses the studio's process; Recreate (Snøhetta) treats the identity as a system of behaviours with adjustable speed, tempo, size, intensity — a brand can be behaviours, not static files; RCA (Studio Koseda) kept crest and typeface fixed across 600+ items while deconstructing the crest into modular applications.

## 3. Responsive logo family and motion signature

- Approved variants: primary, compact, stacked, symbol, monogram — designed alternatives, never arbitrary crops. Preserve silhouette, proportions, letterforms, symbol geometry, core colours, characteristic spacing.
- Select by available space (container queries preferred for reusable components; breakpoints depend on navigation layout and text length). Test each variant at rendered size.
- A motion mark needs a beginning, an end, and a stable resting state.

Motion identity is a consistent set of behaviours: timing, acceleration, deceleration, weight, elasticity, directionality, rhythm, continuity, spatial behaviour.

- Build a behaviour library (logo entrance/transformation/exit, typography reveal/expansion/emphasis, geometry assemble/disassemble, navigation enter/switch, environment ambient/depth/reveal). Each behaviour states timing, easing, initial state, final state, interruption behaviour.
- Use motion tokens, for example `quick 0.16 s power2.out`, `standard 0.34 s power3.out`, `expressive 0.8 s expo.inOut`, `spatial 1.2 s power3.inOut` (illustrative; tune to the character). Tokens let the whole site be adjusted coherently.
- Brand animation (personality, recognition) is not interface feedback (explains what happened; immediate, restrained). Do not play a slow branded transition on every control click.
- Contexts differ: opening, header (static or very subtle), page transition, mobile navigation (lightweight), social video (more expressive), loading, reduced motion.
- Reduced motion keeps identity: morph → crossfade, sweeping reveal → simple appearance, logo → final static, parallax removed but composition kept.

## 4. Organise the identity as an executable system

Five layers: brand foundations (logo, type, colours, symbols) → visual language (composition, geometry, imagery, textures, icons, spatial rules) → behavioural language (motion, transitions, interaction, audio, feedback) → components and layouts → contextual applications (desktop, mobile, campaigns, projects, languages).

Translating guidelines into files gives an AI structured information instead of remembered adjectives:

```text
brand-system/
├── foundations/   color.json typography.json spacing.json symbols.json
├── identity/      logo-variants.json logo-rules.json visual-grammar.json
├── motion/        durations.json easing.json behaviors.json
├── spatial/       camera-presets.json materials.json lighting.json
├── components/    component-rules.json
└── applications/  desktop.json mobile.json reduced-motion.json
```

- Tokens are values; decisions are rules for when and why to use them (primary for dominant structure, accent for meaningful emphasis, display vs body roles, sufficient contrast, no unrelated material mixes). Values give consistency; rules give judgement.
- Variation rules: approved colour combinations, logo variants, minimum sizes, clear space, type roles, layout templates or grammars, permitted crops, animation limits, motion behaviour, mobile alternatives, prohibited combinations.
- Connect identity to content structure (for example project = title, category, location, year, images, description, related items). Different content shapes need different compositions.
- Global brand rules must not force one layout: a cinematic homepage, editorial archive, product explorer, and contact page share the language but use different compositions.
- Components define visual contracts: required content, visual rules, responsive behaviour, motion limits, accessibility requirements.

## 5. A brand specification can be compiled into the site

Brief and references → brand specification (fixed assets, flexible rules, motion, typography, spatial identity) → compiler/validation (assets exist, tokens resolve, variants allowed, responsive adaptation) → HTML/CSS, SVG/Canvas, Three.js, motion.

The skill does not need a real compiler binary. It does need the intermediate representation: write the specification, validate it, and derive CSS custom properties, SVG definitions, materials, and motion tokens from it.

## 6. Test the variation space

- Test cases: default parameters, maximum valid variation, minimum detail, dense content, long text, mobile, reduced motion, and several seeds.
- Invariants that must hold for every output: logo geometry recognisable, typography roles consistent, approved colour relationships valid, contrast satisfied, primary motif present, motion uses the approved language.
- Consistency scorecard: logo integrity, typography, palette, graphic grammar, motion, composition, responsiveness, content fit. Reject variations that weaken recognition.
- Do not optimise for identical output. Rule: keep the identity consistent; let the presentation adapt.

## 7. Anti-patterns

Do not change an existing logo without reason; make every element generative; add dynamic branding just because it is possible; trade recognition for variation; use one layout for every content category; imitate the visual identity of a studio you are studying; assume a CMS template can represent any brand; make everything cinematic; confuse minimalism with removing character; build a system the client cannot maintain.

**Governing principle:** enough consistency to be recognised, enough freedom to stay expressive.
