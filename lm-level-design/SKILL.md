---
name: lm-level-design
description: >
  Rules and a staged build procedure for designing, building and reviewing game
  levels and locations in games seen from above (top-down, three-quarter and
  isometric views, in 2D or 3D): zones, goals, critical path, landmarks, player
  guidance, pacing, gating, rewards, camera visibility, boundaries and object
  placement (props, vegetation, decoration). Use it whenever the user designs,
  plans, lays out, blocks out, builds in an engine, dresses, critiques or reviews
  a level, location, map, dungeon, room, arena or village, or asks about level
  flow, pacing, wayfinding, readability or where to place objects. This includes
  work from a screenshot, sketch or brief, and requests in other languages,
  even when the words "level design" are not used. Free 3D cameras and
  open-world layout get only the general rules. Not for side-view platformers,
  procedural generation algorithms, engine or tilemap troubleshooting, game
  balance or narrative writing.
---

# Level design

Respond in the user's language. Skill version: 1.0.0.

This file holds the terms, the invariants, the staging principles, the short procedure for a small place and a one-line index of every rule. The full rules and the staged procedure for a whole location are in `references/`. Read only the files your task names, each just before it is used.

What to read depends on the request:
- **A narrow question** (Consult): the terms and the rule index in this file, then the one rule you answer from. Skip the procedures.
- **A review:** the invariants in this file, then the files named under "Review". Skip the procedures.
- **Design or building of a small place:** this file and the files the short procedure names. Nothing else.
- **Design or building of a whole location:** this file, then `references/procedure.md` and each reference file at its stage.

## Terms

- **Location**: the whole level.
- **Zone**: a part of a location that is visually and functionally distinct from its neighbours.
- **Sub-zone**: a part of a zone. It inherits the zone's shared traits and has its own function.
- **Goal**: the place or action the player is working toward right now. Phrase it as the player's action and its target: a place, an object, a character, an enemy or an amount ("find the elder", "gather 15 berries").
- **Completion conditions**: what the player must do for the location to count as finished.
- **Critical path**: a route from the location entrance to the location goal that meets every completion condition. If several routes are valid, take the shortest as the example and name the others.
- **Side path**: any route that is not the critical path.
- **Dead end**: a place that can be left only the way the player came in.
- **Loop**: a route that returns to an already visited place by a different way.
- **Marker**: an environment element that indicates direction.
- **Landmark**: a large, recognisable object or feature that the player uses to tell where they are. It is seen from afar or met again and again along the routes.
- **Beat**: a small self-contained episode: combat, challenge, exploration, rest, story moment.
- **Player metrics**: character size and movement: speed, jump height and distance, attack range.
- **Construction metrics**: sizes set by the designer: passage widths, step and cover heights, combat distances.
- **Visible**: in frame at the normal camera position and not covered by other objects, not counting UI. UI counts only if the user says the game relies on it. Visible does not mean noticed or understood: those are playtest questions.
- **Walkable space**: every surface the character can reach and stand on: ground, a floor, a platform, a bridge.
- **Play space**: the part of the walkable space the player uses to progress: the paths, the combat areas, and the space in front of entrances and interactive objects.
- **Content rules**: the project's own decisions on where each kind of interaction goes, where the project or the user has made them. The builder does not invent them: the staging principles below are the defaults (C3).
- **Scheme**: the plan of a whole location made before building, kept as data and shown to the user as a picture (`scheme.md`).

## Files

| File in `references/` | Contains | Read |
|---|---|---|
| `top-down-2d.md`, `isometric-2_5d.md` | projection rules T and I | first, for the project's projection |
| `rules-presentation.md` | rules 6, 11, 12, 13 | before the short plan, or before the zone sheets (stage 3) |
| `composition.md` | CP1–CP17, placement procedure, tests | before the short plan, or before the zone sheets and dressing (stages 3, 5) |
| `templates.md` | output templates | a whole location, a review |
| `procedure.md` | the staged procedure, stages 0–7 | a whole location only |
| `rules-layout.md` | C1–C3, rules 1–5, 7–10, 14 | a whole location: before the scheme (stages 1–2) |
| `checks.md` | how to verify each invariant | a whole location: before the blockout and before verification (stages 4, 6) |
| `scheme.md` | how to write the scheme as data and draw it with `scripts/scheme_svg.py` | a whole location: at stage 2 |
| `example.md` | a worked example: stages 0–3 on one small location | a whole location: to see the format of an artifact |

## How to apply

- **Mode.** Pick one from the request:
  - **Design**: create, plan or build a place. Follow the short procedure or the staged procedure, by scale.
  - **Review**: evaluate an existing location from a screenshot, scheme or description.
  - **Consult**: a narrow question. Answer it directly from the relevant rules, without a full pass.
- **Scale.** Decide the scale. A small place is one to three rooms or screens: a room, a pair of rooms with a passage, a yard. It gets the short procedure below. A whole location has several zones on a route, with its own locks, pacing or rewards. It gets the staged procedure in `references/procedure.md`. Apply only the rules that make sense at the scale.
- **View.** This skill covers games seen from above: top-down, three-quarter and isometric views. The view decides, not the technology: 2D sprites and 3D geometry under such a camera are both covered. Identify the view. If unclear, ask. Read the matching file: `top-down-2d.md` for top-down and three-quarter views, `isometric-2_5d.md` for isometric. For a hybrid, read both.
- **Outside the scope.** The skill has no rules for side-view platformers, for games with a free, first-person or third-person 3D camera, or for the world-scale layout of an open world (regions, roads, density). If the task is one of these, say so at the start of the answer. Then apply only the core rules, the invariants and `composition.md`, and name the questions they do not cover: camera, jumps, sightlines, navigation across the world. A single location inside an open world (a dungeon, a settlement, a camp) is an ordinary location and is covered.
- **Domain.** The rules were written and tested for a small authored action-adventure or exploration location: a set camera, a path, an environment, a reward. In a puzzle room, a tactics map, a stealth level, a hub or an escape scene, what makes a level good changes. There, keep the blockers, say which rules you switch off and why, and do not force the rest.
- **Checkpoints.** In design mode, stop and wait for the user's answer: once for a small place, with the short plan; three times for a whole location, after stage 1 with the context sheet, after stage 2 with the scheme, and in stage 5 with the shots of the first dressed zone. Send each as its own message, and say what you need: approval or changes. If the user says to decide yourself or not to show the intermediate steps, or if you cannot ask, do not stop: write the same artifacts into the plan, and list your decisions as assumptions in the report. Review and Consult have no checkpoints.
- **Statuses in review:** satisfied / violated / not verified / not applicable.
  - Detail only "violated" (where it happens, how to fix it) and "not verified" (what data is missing).
  - List "satisfied" and "not applicable" as rule numbers only.
  - Never mark a rule "satisfied" without data that confirms it.
- **Basis.** With every "satisfied" and "violated", say what it rests on: the scheme, a script run, a game shot, or the observation of a player. A verdict covers only the scenario it was checked in.
- **Playtest checks.** Checks marked *(playtest)* cannot be judged from a scheme. List them separately as playtest tasks. All your judgments are preliminary: blockout and playtest are the final test.
- **Numbers** in the rules are defaults. The user's values take precedence.
- **Deliberate departures.** If the user deliberately departs from a rule, it is not an error. Note it and do not count it as a violation.
- **Priority when rules conflict:** the blockers, then the defaults (see Invariants), then 12, then 6, then 3 and 5, then the rest. In placement: clear paths (CP1), then logic (CP15), then naturalness (CP16), then boundaries (CP17), then composition.

## Invariants

These are the basics that a human designer does not get wrong. Check them at every gate of a procedure and first in a review, before any other rule. They come in two levels.

### Blockers

The level does not work. A blocker is always an error: fix it before anything else.

- **V3. Everything used is reachable.** The character can get from the start to the goal. Every entrance and every usable object can be reached and used from a spot where the character can stand, and entrances face the route that leads to them (CP15).
- **V9. Progress cannot be lost.** No state the player can reach leaves the location impossible to complete: a spent key, a door closed behind, a block pushed into a corner, a one-way drop. The only exception is a state that leads to a reset the game provides (rule 8).

### Defaults

The level works, but it reads as a mistake. Each default except V1 holds unless the plan names a deliberate departure and its reason. A script or a glance gives candidates, not verdicts: look at each candidate in a game shot, then fix it, name it as deliberate, or report it as a false alarm of the check.

- **V1. Nothing the player must see is hidden.** At the normal camera position, with every wall standing as it does while the character is not next to it, the player sees: the character at the start, the floor of the path, every passage, every interactive or key object (lever, door, chest, pickup, exit, reward, NPC) by the moment it is needed, and the furnishing that makes a room read as its place. Solve this by layout: what must be seen stands outside the strip that a camera-side wall or a tall object hides, and passages are in walls that face the camera. A wall that fades near the character still hides its strip from everywhere else, so a fade never makes a layout pass. Only a secret that the brief or the user asks for is hidden, and it has a cue. The builder grants no other exception: when a check or a shot shows something hidden, change the layout (a deeper room, an opening in another wall, a lower wall). Do not name the case deliberate or unavoidable.
- **V2. Paths are clear.** No object with collision stands on the critical path or any other path, unless the story, the gameplay or the place itself requires it there. Combat spaces may contain obstacles (CP1).
- **V4. Neighbours make sense.** Every object fits its neighbours and its surface: hazard, use, supply, support, access, role (CP15).
- **V5. Order matches origin.** Man-made things are ordered and natural things are irregular, also when both share one zone. No natural objects stand in a visible row, at an equal step or packed into a wall. The fill inside a mass is exempt (CP7, CP8, CP9, CP16).
- **V6. The location is bounded, softly.** All walkable area belongs to a zone with a purpose. The walkable space ends at something that really stops movement (an impassable surface, a wall, a large object, a dense mass), never at a chain of objects placed to plug a gap (rule 2, CP17).
- **V7. The main reward is in focus, and the level ends in safety.** The main reward is the focus of its view, and the space around it supports it. Every reward reads as a reward, distinct from the environment and from danger. When the player takes the main reward or the level ends, no enemy is attacking them, unless a finish under threat is the named intent (rule 13, CP2).
- **V8. No large dead area.** A mass the player cannot enter is fine where it has a job: it frames a path, closes an edge of the map, surrounds a place. What is not allowed is a large solid piece of the map that the player neither enters nor sees and that has no purpose (rule 14).

A small place is checked by step 5 of the short procedure. For a whole location, verify the invariants as `references/checks.md` describes, or by reasoning from the scheme when there is no engine.

## Staging

How events and their objects stand. These principles hold at every scale, unless the brief or the project's content rules say otherwise. Do not write content rules of your own.

- **Guard before goal.** The player meets the guard first and what it guards after: the mechanism or the reward stands past the enemy, at the far end of its floor. Enemies are spread over the floor, not bunched.
- **A mechanism stands aside.** A plate, a lever or a switch is not on the line the player walks anyway, where it would be used in passing. It stands by a wall, in a corner or in a niche, in plain view, so that using it is a decision.
- **A landing before a hazard.** Behind every entrance there is free floor in view, where the character stands and sees what comes next, before spikes, a drop or the reach of an enemy.
- **Reward in calm and in plenty.** The main reward is taken when nobody attacks. It stands in the focus of its room, in full view, clear of walls and doors, and the wealth of the place (gold, trophies, offerings) lies around it in view, not behind it.
- **Cover is furniture.** What the player hides behind or walks around in a fight is the furniture of this place, standing where its people would put it. A fight is not a reason for a pile of crates in the middle of a hall.
- **A door leads somewhere.** Every door, gate and opening leads to a place the player can name. Where enemies come from is a place of the world too.
- **Rest in safety.** A checkpoint or respawn point stands in view from the path, where the fight does not return.
- **One place, one job.** A room or a stretch of the path holds one event and what belongs to it. Several interactive objects are not gathered in one view.

## Short procedure: a small place

It has no asset inventory, no context sheet, no scheme, no area shares and no invariant table.

1. **Read** the brief, the project's catalogue and metrics, and the projection file. Then read `rules-presentation.md` and `composition.md`.
2. **Write the short plan**, for each room:
   - what this place is in the world, who uses it and what they do there;
   - the events of the brief in the order the player meets them, each placed by the staging principles;
   - a table "object, where, why". "Where" is a position relative to a wall, a corner or another object. "Why" is the use by the people of the place, or the event;
   - the layout: which walls are on the camera side, where the passages are, and that nothing the player must see lies behind a camera-side wall (V1);
   - the size. It comes from the content: the furniture of the function, the floor the event needs and the paths between them. A room is not made bigger than that;
   - the assumptions: every decision the brief did not give.
   Send the plan to the user if they can answer (see Checkpoints).
3. **Build** each room complete, with its events and its furnishing, large things first: floor and walls, events, furniture grouped by use, then small things where they are used.
4. **Shoot and fix, room by room.** Take a frame from the game camera with every wall standing. Look at it and answer:
   - What do the walls and the corners hold? Each one carries something of the place or is a passage.
   - Is the room bigger than its function and its event need? A wide bare floor means yes: make the room smaller or furnish it.
   - Are there enough things in the frame to name the place without the plan?
   - Is anything the player must see hidden or cut by the frame? Does any object overlap another, float, or face away from its use?
   Fix what the frame shows: move, turn, add or replace first, and remove last. Shoot again. Do at least two rounds for each room, and stop when a new frame gives nothing to fix.
5. **Check.** Walk the route from the start to the goal by script or by play (V3, V9). By script, test every object of each room, furnishing included, for cover by a camera-side wall or a tall object at the normal camera position with every wall standing, and fix each hit by layout (V1). Test that no collider stands on a path (V2).
6. **Independent look.** The one who built the place does not grade its look. Give the final shots, without the plan, to a reviewer that has not seen the build: a sub-agent or a fresh session that reads `composition.md` and the projection file. If you have neither, close the plan and write down what each shot shows before you compare it with the plan. For each shot the reviewer says what this place is and who uses it, where the player goes next, what can be used here, and what looks empty, odd, hidden or placed for no reason. An answer that needs the plan is a finding. Fix the findings as in step 4.
7. **Report:** what was built and how to run it, the assumptions, and what the final shots and checks still show as wrong.

## Staged procedure: a whole location

Follow `references/procedure.md`: asset inventory, context, scheme, zone sheets, blockout, dressing, verification, report.

## Review

1. Read the projection file, `rules-layout.md` and `rules-presentation.md`. If the material shows object placement (a screenshot or a dressed scheme), read `composition.md` too.
2. Check the blockers, then the defaults, then the rules that apply at this scale and view. Say in words what is wrong, then give the rule number: "the door cannot be approached from its front side (CP15)".
3. Say what the material cannot show (a single frame says nothing about collision or about what lies outside it). If nothing is confirmed, say so: do not invent findings to fill the list.
4. Use the review template from `templates.md`.

## Consult

Find the rule in the index below, open its section in the file, and answer from the full text: the index line drops the exceptions. Give the decision, the condition it depends on and a quick way to check it.

## Rule index

One line per rule. The line is a reminder, not the rule: the full text, the exceptions and the checks are in the files.

**Context and layout** (`references/rules-layout.md`)
- **C1 Mood and meaning:** taken from the story, then the type of place, then the genre.
- **C2 Key idea:** if the location has its own mechanical idea, every major zone uses it.
- **C3 Content rules:** the project's own, followed where they exist; the builder writes none, the staging principles are the defaults.
- **1 Metrics and scale:** all sizes come from player and construction metrics; zones are sized against the camera frame.
- **2 Zones and sub-zones:** neighbours differ in at least two features, every exit has a purpose, all walkable area belongs to a zone.
- **14 Area budget:** area follows use; every mass has a job; no large piece of the map is dead.
- **3 Goal:** the location and each zone have a goal, phrased as an action and its target, that reads from the space.
- **4 Landmarks and preview:** landmarks seen from afar or met repeatedly; goals and rewards are previewed before they are reachable.
- **5 Guidance:** subtle and medium means by default; markers of one purpose follow one principle.
- **7 Loops, side paths, returns:** loops over dead ends; every side path ends in a reward or a connection.
- **8 Gating:** story locks first; every lock is visible before its key; a mandatory key cannot be missed; progress cannot be lost.
- **9 Rhythm and pacing:** beats tied to zones, each with the player's decision; a safe start; tension alternates with rest; one encounter to a screen, laid out as rest, guards, then what they guard; the climax comes last, on the taught mechanics, with at most a short resolution after it.
- **10 Teaching:** show safely, raise the stakes, develop, twist.

**Presentation** (`references/rules-presentation.md`)
- **6 Visual language:** same function, same cue; one cue per category.
- **11 The environment tells the story:** details show what happened here; nothing is placed to fill space.
- **12 Visibility and camera:** the character, threats and landing spots are always visible; a drop shows its bottom; only a secret the brief asks for is hidden; solve it by layout.
- **13 Rewards:** communicated, in focus and in plenty, staged by value; decoration does not look like a reward; the threat is seen before the reward; the level ends in safety.

**Placement** (`references/composition.md`)
- **CP1 Paths first:** paths are free of colliders; an obstacle on a path needs a reason; a fight area is furnished by the place.
- **CP2 One dominant:** one focus per key view, with local contrast and space around it.
- **CP3 Three size classes:** large, medium, small, placed in that order.
- **CP4 Groups, not even scatter:** gaps between groups are larger than gaps inside them.
- **CP5 Pockets and filled edges:** small detail is concentrated; walls and corners carry something; a room is no bigger than its content.
- **CP6 Placement by use and physics:** objects stand where they would be used or would end up.
- **CP7 Order and irregularity:** set per layer; man-made is aligned, natural is irregular.
- **CP8 Natural distribution:** clusters with clearings, mixed sizes, no packing.
- **CP9 Repetition:** neutral objects repeat, distinctive ones appear once per view.
- **CP10 Edges and grounding:** ragged edges, detail at the base of objects, covered seams.
- **CP11–CP14 Key views:** value hierarchy, balance, depth and framing, focus position.
- **CP15 Object-to-object logic:** hazard, use, supply, support, access, role and surface.
- **CP16 Naturalness:** no mirror pairs, rows, equal steps or natural fences.
- **CP17 Boundaries:** what really stops movement makes the boundary; never a chain of objects or a plug.

**View** (`references/`): T rules in `top-down-2d.md`, I rules in `isometric-2_5d.md`.
