"""Check which research topics (sections 150-222) appear in a skill variant

Prints one line per topic: how many probe terms occur in the skill text.
"""
import sys, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
variant = sys.argv[1] if len(sys.argv) > 1 else "_skill-v2.0"
skill = chr(10).join(f.read_text(encoding="utf-8") for f in sorted((ROOT / variant).rglob("*.md"))).lower()
print("checking:", variant)

PROBES = {
    # 150-157 procedural interaction, editors, persistence, navigation, testing
    "150 document model / commands": ["document model", "command", "undo", "redo"],
    "150 tool state machines": ["state machine", "xstate", "tldraw", "pointer capture", "pointercancel"],
    "150 connection graphs": ["react flow", "isvalidconnection", "connection graph"],
    "151 editors / authoring": ["transformcontrols", "multi-select", "group transform", "konva"],
    "152 persistence / autosave": ["autosave", "schema version", "migration", "conflict", "crdt"],
    "153 navigation models": ["navigation model", "object-based navigation", "spatial navigation", "breadcrumb", "mini-map", "compass"],
    "154 spatial storytelling": ["narrative state", "scrollyvis", "scrollytelling", "progressive disclosure", "guided"],
    "155 node editors / graphs": ["node editor", "data-flow", "topological", "typed node", "graph evaluation"],
    "156 AI production roles": ["decision gate", "creative decision log", "hypothesis", "visual reviewer"],
    "157 browser testing loop": ["playwright", "test plan", "axe-core", "screenshot test", "console"],
    # 162-169 originality, metaphors, generative exploration, critique
    "162 originality": ["novelty", "surprise", "cross-domain", "creative intention"],
    "163 visual metaphor": ["metaphor"],
    "164 generative design space": ["design genome", "genotype", "shape grammar", "creative territor"],
    "165 multi-objective": ["pareto", "hard constraint", "soft preference", "weighted"],
    "166 visual critique": ["uiclip", "visual defect", "evidence", "grayscale"],
    "167 iteration / stopping": ["iteration log", "stopping condition", "known-good", "alternative branch"],
    "168 creative workflow": ["inspectable", "candidate", "rejection", "art-direction specification"],
    # 172-178 composition and psychology
    "172 visual psychology": ["gestalt", "figure-ground", "asymmetr", "visual weight", "nielsen"],
    "173 3D composition": ["silhouette", "negative space", "focal", "screen-space", "depth cue"],
    "174 attention / affordance": ["eye-track", "guess", "affordance", "discoverab", "hover"],
    "175 typography": ["line length", "clamp(", "arabic", "rtl", "variable font", "optical"],
    "176 studio cases": ["immersive garden", "era residential", "kidsuper", "ultrasupercity"],
    "177 review tests": ["grayscale", "thumbnail", "blur", "scorecard", "visual rhythm"],
    # 181-195 generative visual systems
    "181 seeded randomness": ["seed", "deterministic"],
    "182 procedural typography": ["variable font", "font-variation-settings", "kinetic typography", "textpath"],
    "183 SVG engine": ["svg", "feturbulence", "fedisplacementmap", "filter region", "textpath"],
    "184 layouts": ["subgrid", "container quer", "layout grammar", "content-aware"],
    "185 procedural illustration": ["flow field", "contour", "topographic"],
    "186 3D typography": ["troika", "sdf", "extrud"],
    "187 real-time graphics": ["noise", "flow field", "falloff", "pointer"],
    "188 content/sound/scroll": ["audio", "scroll progress", "amplitude"],
    "189 responsive generative": ["complexity tier", "container", "cqi"],
    "190-191 graphic engine / export": ["viewbox", "progressive enhancement", "renderer abstraction"],
    # 196-206 brand systems
    "196 fixed/flexed/free": ["fixed, flexed", "flexed", "flexible identity"],
    "197 adaptive logos": ["responsive logo", "logo variant", "wordmark", "monogram"],
    "198 motion identity": ["motion identity", "motion token", "easing", "interruption"],
    "199 brand system layers": ["brand system", "foundations", "behavioural language"],
    "200 studio cases 2": ["mersi", "cosmos", "mat voyce", "pendragon"],
    "201 reverse-engineer": ["reverse-engineer", "reference matrix", "design grammar"],
    "202 design-system compiler": ["compiler", "brand specification", "visual contract"],
    "203 dynamic identity QA": ["invariant", "brand consistency"],
    "204 identity assessment": ["brand maturity", "existing brand"],
    # 208-222 environments
    "208 procedural architecture": ["feature node", "blockout", "the finals", "style-specific"],
    "209 terrain": ["heightfield", "erosion", "flow map", "mask"],
    "210 vegetation": ["biome", "cluster", "poisson", "species", "impostor"],
    "211 cities": ["parcel", "road graph", "zoning", "frontage"],
    "212 water": ["gerstner", "fresnel", "caustic", "refraction", "river"],
    "213 atmosphere": ["hdri", "volumetric", "preset", "atmospheric perspective"],
    "214 storytelling": ["what happened here", "functional", "narrative detail", "evidence"],
    "215-216 ecology / controls": ["site analysis", "artist", "override", "as-built"],
    "217-218 delivery": ["instancedmesh", "spatial cell", "tile", "bake"],
    "219-220 workflow": ["world-building", "anti-pattern", "landmark"],
    # 123-149 twins, animation
    "124-129 twins / telemetry": ["sensorthings", "ifc", "3d tiles", "citygml", "coordinate", "telemetry", "stale"],
    "135-144 animation": ["animationmixer", "crossfade", "retarget", "ik", "verlet", "rapier", "fixed timestep"],
}

total = 0
found_total = 0
for topic, terms in PROBES.items():
    hits = [t for t in terms if t in skill]
    total += len(terms)
    found_total += len(hits)
    missing = [t for t in terms if t not in hits]
    print(f"{topic}: {len(hits)}/{len(terms)}" + (f"  MISSING: {', '.join(missing)}" if missing else ""))
print(f"TOTAL probes found: {found_total}/{total}")
