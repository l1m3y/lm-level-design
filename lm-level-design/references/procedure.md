# Staged procedure for a whole location

Read this file when you design or build a whole location: several zones on a route, with its own locks, pacing or rewards. For a room, a pair of rooms or another small place, use the short procedure in `SKILL.md` and do not read this file.

Work from the whole to the parts: the scheme before the build, large things before small ones. Each stage produces an artifact and ends with a gate. Do not start a stage before the gate of the previous one passes. If a later stage shows that the scheme is wrong, go back, change the scheme, and rebuild from it. Do not patch the level so that it drifts away from the scheme.

A gate passes on what its stage can show. A check that needs a game frame or a player cannot pass on paper: record it as planned, with the stage that will verify it, and never count it as passed.

Write the artifacts into the plan of the location, using `templates.md`. `example.md` shows the format and the depth of the artifacts of stages 0–3 on one small location. It is not a layout to copy, and its content rules belong to its project: do not write such rules yourself.

## Stage 0. Asset inventory

- Read the brief, the metrics and the list of available assets. Read the projection file. If the project already has content rules, read them.
- Sort the available objects by role: terrain and boundary, man-made kit, natural kit, dominants and landmarks, interactive, enemies and hazards, rewards, markers and light.
- List the kinds of interaction the project has (a chest, a pickup, a rest point with respawn, a lever, a dialogue, a story scene, a mechanic tied to a place): what each does, whether it is used up, whether it saves progress.
- Name the gaps. Plan only what the asset inventory can build. If it has no cliffs and no water, the scheme does not rely on a boundary made of them.
- **Artifact:** the asset inventory. For design on paper with no asset list, list the kinds of objects you assume.
- **Gate:** every role the location needs has an object, or the gap has a workaround.

## Stage 1. Context

- Read `references/rules-layout.md`.
- Settle the mood (C1), the key idea (C2) and the metrics (rule 1).
- Do not write content rules. If the project has them, follow them. Otherwise the staging principles of `SKILL.md` are the defaults, and a decision they do not give (how often a rest point comes, how far a key lies from its lock) is written down as an assumption (C3).
- **Artifact:** the context sheet: the mood with its source, the key idea, the metrics, the gaps in the assets, the assumptions.
- **Checkpoint:** send the context sheet to the user as its own message and wait for approval or changes (see Checkpoints).
- **Gate:** mood, key idea and metrics are stated and approved. Where there is no approval, they are listed as assumptions.

## Stage 2. Scheme

- Read `references/scheme.md`.
- Decide, in this order:
  1. **Zones and sub-zones:** for each, a purpose, a goal, a shape and a size. The size comes from what the zone holds: the furniture of its function, the floor its event needs and the paths between them (rules 2, 3, 14). A zone that is meant to be symmetrical is shaped for it now: its entrance and its dominant lie on its middle axis (CP7).
  2. **Terrain and boundaries:** water, cliffs, heights, walls, masses the player cannot enter. Every side of every zone has something that stops movement, and every mass has a job (rules 2, 14, V6).
  3. **Paths:** the completion conditions, the critical path, side paths and loops, every lock and what opens it. If progress can be lost (a spent key, a door that closes, a pushed block, a one-way drop), how the player recovers (rules 5, 7, 8, V9).
  4. **Places with an interaction:** every one of them, each placed by the staging principles and by the project's content rules, if it has them. An encounter is one place. What stands inside it is decided in its zone sheet.
  5. **Beats and the finish:** beats tied to zones. For each significant beat, what the player decides, what tells them so and what a mistake costs. Where the main reward and the exit are, and why nobody attacks the player there (rules 9, 10, 13).
  6. **Landmarks and previews:** what is seen, and from where (rule 4).
  7. **Projection rules that shape the layout:** T3–T8 (and T9 for an overworld), or I2–I5 and I8 (and I7 for tactics on a grid).
- Write these decisions down as data and run the script (`references/scheme.md`). It draws the picture, computes the areas and path lengths, and warns about what cannot work. Use its numbers. Fix every warning, or say why it stands.
- **Artifact:** the scheme: `scheme.json`, the picture and the tables of the scheme template.
- **Checkpoint:** send the scheme to the user as its own message, the picture first (the file, or its path if the chat cannot show it), and wait for approval or changes (see Checkpoints).
- **Gate:** the script prints no warning that is not explained. The checks of rules 1–5, 7–10 and 14 and of the projection rules named above that a scheme can show pass. V3, V9, V2, V6, V7 and V8 hold on the scheme. No zone lacks a purpose, no area lacks a zone, and every place with an interaction follows the staging principles.

## Stage 3. Zone sheets

- Read `references/rules-presentation.md` and `references/composition.md`.
- For each zone, write a sheet: its function in the world (who uses the place and for what) and the set of objects that makes it read as that, order by layer, the dressing and openings of each boundary, what each wall and corner holds, paths and entrances, dominant, object kit with counts, story details, guidance, the make-up of each encounter, rewards.
- Once for the location, fix the cue of each category (rule 6).
- **Artifact:** one sheet per zone.
- **Gate:** every zone has a function in the world, or it is merged into a neighbour or cut. Every object in a kit exists in the asset inventory. Every opening in a boundary has a purpose. The checks of rules 6, 11, 12 and 13 that a sheet can show pass.

## Stage 4. Blockout

- Read `references/checks.md`.
- Build from the scheme: the base surface, paths, terrain, colliding masses, the collision of every boundary, gates, interactive objects, enemies, rewards. No decoration yet.
- **Artifact:** a level that can be played, plus an overview shot.
- If the user is available, offer them a play of the blockout before dressing: changes are cheap now. If you cannot ask, continue.
- **Gate:** the level can be completed from the entrance to the goal. Checks V3, V9, V1, V2, V6, V7 and V8 pass. The overview shot matches the scheme.

## Stage 5. Dressing

- Dress one zone at a time by the placement procedure in `composition.md`: dominant, then masses, then groups, then small detail. The man-made layer comes before the natural layer.
- **The first zone is the benchmark.** Pick a zone with a clear function in the world and dress it to the finish before touching the others. Take its shots, put them through the independent review of stage 6 and fix what it finds.
- **Checkpoint:** send the shots of the benchmark zone to the user and wait for approval or changes (see Checkpoints). What the user changes there holds for every other zone.
- After each further zone, take a shot from its key view with every wall standing, answer the questions of step 4 of the short procedure in `SKILL.md`, and fix what the shot shows before starting the next zone.
- **Artifact:** the dressed level.
- **Gate:** each zone passes the checks of CP1–CP17 that apply to it.

## Stage 6. Verification

- Run all the checks again: dressing often breaks V1 and V2. Add V4 and V5.
- Run the tests in section 7 of `composition.md` and the checks of the projection file.
- Take final shots of the key views.
- **Independent review.** Do it as step 6 of the short procedure in `SKILL.md` describes.
- **Artifact:** check results, shots and the findings of the review.
- **Gate:** no blocker fails. Every V1 candidate is fixed by layout. Every other candidate of a default and every finding of the review is fixed, named as deliberate or reported as a false alarm. Remaining rule violations are listed.

## Stage 7. Report

Write the build report from `templates.md`: what was built, what differs from the scheme, invariant results, open risks, decisions made without the user's approval, playtest tasks.

## Design on paper

With no engine, do stages 0–3. In place of stages 4–6, describe the placement of each zone as positions (see "How to describe a placement" in `composition.md`) and check the invariants by reasoning. Naming the objects of a zone is not a placement.
