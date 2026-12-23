# Interaction systems, editors, persistence, and testing (reference)

Load this file when a project is a configurator, planner, constructor, diagram or node editor, creative canvas, simulation editor, or any application where visitors create or change something. Summarizes research sections 150–157 and 162–167.

## 1. Build experiences from rules, not hard-coded actions

Identify the system type first. Each type needs its own model; do not implement every one as independently draggable objects.

| System | Visitor activity | Model it needs |
|---|---|---|
| Configurator | Changes predefined options | Valid options model |
| Constructor | Combines compatible components | Component compatibility and assembly rules |
| Planner | Arranges objects in a space | Spatial constraints |
| Diagram editor | Connects related elements | Graph model |
| Procedural generator | Adjusts parameters to generate results | Parameter schema and deterministic rebuild |
| Creative canvas | Places, transforms, combines elements | Selection and transformation system |
| Simulation editor | Changes inputs, observes outcomes | Simulation state and ownership rules |

## 2. Separate the document model from its rendering

The scene graph is a display of the application state, not the database. A document holds configuration (modules, options), constraints (compatibility, limits, requirements), and presentation (positions, camera, materials, selection).

```text
User input → interaction controller → command → domain rules and validation
  → document state → 3D scene | HTML interface | measurements | export data
```

This gives refresh-safe rebuilds, save/export, validation before apply, renderer swaps, and multiple views of one state.

## 3. Use commands for meaningful operations

Represent completed actions as commands (`ADD_MODULE`, `REMOVE_MODULE`, `MOVE_OBJECT`, `ROTATE_OBJECT`, `CHANGE_FINISH`, `CONNECT_COMPONENTS`, `DISCONNECT_COMPONENTS`, `CHANGE_DIMENSIONS`, `RESTORE_CONFIGURATION`). A command describes a user-meaningful action, not an arbitrary mesh mutation. Commands make undo, redo, history, export and collaboration tractable.

## 4. Make interaction modes and tools explicit

The same drag can mean orbit, move, resize, connect, measure, select, or annotate. Give the editor explicit modes (navigate, select, move, assemble, measure) with visible active-state feedback.

Model each tool as a hierarchical state machine (tldraw is a reference: idle → hovering → pressed → dragging/translating → releasing → commit/cancel). Only one primary tool interprets input. Benefits: explicit behaviour, blocked invalid transitions, guaranteed cleanup on release, shared logic across input devices, testable states. XState v5 is a stable reference; verify current versions and API status before adopting newer majors.

## 5. Design constraints before controls

Write the validation rules first. A simplified check:

```js
function canConnect(a, socketA, b, socketB) {
  if (a.id === b.id) return false;
  if (socketA.category !== socketB.category) return false;
  if (!socketA.compatibleTypes.includes(b.type)) return false;
  if (socketA.isOccupied || socketB.isOccupied) return false;
  return true;
}
```

Visual proximity is not compatibility: snap only when the connection is valid. Real validation also covers orientation, dimensions, load, and required intermediate parts.

## 6. Graphs, modules, and pointers

- Connection graphs: nodes = objects, edges = valid relationships (power, signal, assembly). React Flow with `isValidConnection` is a suitable foundation for node-and-edge interfaces.
- Dual editors: a logical diagram and a 3D assembly on one shared model. Selecting a node highlights its component; connecting in the diagram updates the assembly; moving in 3D keeps the logical link.
- Pointer interactions: Pointer Events + pointer capture. Sequence: `pointerdown` → find object and mode → capture → store start state → compute movement → apply snapping/constraints → preview → `pointerup` validate and commit → `pointercancel` restore → release capture and clear transient state. Set `touch-action` per region; never disable page scrolling for the whole page because one viewer supports dragging.

## 7. Authoring tools and undo

- Foundations: Three.js `TransformControls` (basic translate/rotate/scale), tldraw (document canvas), React Flow (node graphs), Konva (2D canvas), custom (specialised 3D). Choose by problem; do not adopt an infinite canvas for a few draggable objects.
- Multi-selection: single, additive, range/area, filtering, group transformation around a group pivot, clear feedback, recovery. Group selection does not merge object identities.
- Coordinates: centralise conversions between client, canvas-local, projected, world, object-local, and grid space. A CSS pixel is not a world position.
- Undo/redo separates document state (objects, geometry, connections, properties) from session state (camera, selection, active tool, open panel).

## 8. Persistence

- Document vs session: project ID, schema version, objects, connections, constraints, materials, settings, assets belong to the document; camera, selection, tool, panels belong to the session.
- Autosave: begin transaction → preview in memory → validate → commit command → mark dirty → schedule save after idle or checkpoint → confirm. Never report saved before the store confirms.
- Schema versions: detect version → migrate → validate → preserve unsupported fields → report unrecoverable data instead of silently discarding.
- Collaboration (only when the product needs it): exclusive locks, last-write-wins, OT, CRDT, or server-authoritative commands. Define undo ownership; never reverse another user's completed action.

## 9. Node editors and procedural graphs

- Graph types: data-flow, dependency, relationship, assembly, state, hierarchical, procedural. Enforce the rules of the type you chose (for example type-compatible sockets on a data-flow graph).
- Nodes are typed components: type, inputs, outputs, accepted data types, required/optional inputs, configuration, validation, visual representation.
- Evaluate before rendering: required inputs connected, types compatible, unsupported cycles absent, output node present, values in range, dependencies available, executable order (topological sort for DAGs; define an explicit strategy for cycles).
- Separate graph evaluation from graph UI. Recompute incrementally: input signature → cached output → recompute only changed nodes → invalidate downstream.

## 10. Creative production loop and browser testing

- Roles in one workflow: creative director, UX designer, technical architect, 3D artist, motion designer, developer, QA, visual reviewer.
- Decision gates: requirements understood → concept relevant and distinguishable → experience flows make sense → architecture fits → prototype works in a browser → content and function complete → critical defects resolved → reviewed across target conditions.
- State hypotheses, not wishes. "The hero looks generic because the product occupies too little of the composition" → run a targeted experiment. Keep a creative decision log (decision, reason, consequences, rejected options).
- Classify feedback: functional defect, technical defect, visual defect, usability defect, creative preference, content defect. Fix functional defects instead of debating them.
- Browser loop: start → open → inspect initial viewport → navigate → test interactions → screenshots → console/network → responsive → fix worst defect → repeat.
- Evidence types: accessibility snapshots (structure), screenshots (appearance), console/network (failures), assertions (outcomes). None replaces another.
- Playwright test agents (planner, generator, healer): a healer that repairs a test does not prove the app is correct. Check whether the failure came from a broken site, stale selector, wrong expectation, flaky interaction, environment, or intended design change.
- Write behaviour-oriented journeys (load → wait interactive → act → verify material, label and summary change → save → reload → verify restored). Generate scenarios from the same state machine; prioritise important and invalid transitions and recovery.
- Screenshot tests need deterministic states: fixed camera, viewport, selection, material, animation position, no unseeded randomness, fonts and assets ready.
- Accessibility: automated checks plus manual keyboard, focus visibility, screen-reader access, non-drag alternative, reduced motion, touch, text over a 3D background, and a non-3D route to important information.
