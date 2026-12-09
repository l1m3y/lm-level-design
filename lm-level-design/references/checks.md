# Checks for the invariants

Read this file before the blockout (stage 4 of `procedure.md`) and again before the final verification (stage 6).

This file describes the checks. It holds no ready scripts: when you can run the project or scripts in the engine, write each check for this project. Without engine access, check the invariants by reasoning from the scheme, and give that as the basis.

## How to run

- Keep the check scripts next to the level, not in shared project code.
- After the blockout, run V3, V9, V1, V2, V6, V7 and V8. After dressing, run all of them again and add V4 and V5. Dressing often breaks V1 and V2.
- Report the numbers, the names of the objects and the method you used.
- The numbers below are defaults. The project's metrics take precedence.

## How to treat a result

- **Blockers (V3, V9).** A failure is an error. Fix the level.
- **Defaults (V1, V2, V4–V8).** A hit is a candidate. Look at it in a game shot from the player's camera, then do one of three things: fix the level, name the case in the plan as deliberate with its reason, or report it as a false alarm of the method and say why. A V1 hit is never named deliberate: fix the layout, unless the object is a secret the brief asks for.
- Do not loosen a threshold to make a hit go away. If a method does not fit this project (for example a ray test in a sprite game), say so and describe what you used instead.
- A check proves only what it measures. Each check below names its limit.

## Blockers

**V3. Reachability.**
- Run pathfinding with the character's real body size from the player start to the goal, and to the spot from which each entrance and each usable object is used: within interaction distance, on the right side, on the right floor.
- Test each object with the gates in the state they have when the player needs that object.
- Pass: every route exists, and each entrance faces the side its route arrives from.
- Then complete the level once by playing or by simulating the inputs.
- Limit: one successful run proves that one solution exists. It says nothing about the other branches: that is V9.

**V9. Lost progress.** This check applies when the level has state that can be lost: keys that are consumed, doors that close behind the player, pushable blocks, one-way drops, switches that cannot be reset, limited resources.
- List these state changes.
- For each branch where the player spends or loses something, test that the goal can still be reached afterwards. On a small level, search all states: on a grid, a breadth-first search over block positions, key counts and door states is enough.
- Pass: from every state the player can reach, the goal can be reached, or the state leads to a reset the game provides (a checkpoint, a reset switch, a key that comes back).
- Limit: on a large level you test only the branches you listed. Name them.

## Defaults

**V1. Occlusion.** For every object, find what covers it on screen: interactive and key objects first, then all furnishing and decoration. Test with every wall standing, with no fade and no cut-away. Use the method that fits the renderer.
- **2D sprites:** list everything drawn above the object (a higher layer, z-index or Y-sort position) whose image overlaps it on screen, and report the share of the object that is covered. Colliders say nothing here: a sprite without a collider covers as well as one with it.
- **3D geometry:** test lines from the base, the centre and the top of the object toward the camera. With an orthographic camera the lines run along the camera's view direction. With a perspective camera they run to the camera position. Include decoration that has no collider: use its visual bounds.
- Test with the character at the entrance of the object's room or zone and at the approach to the object. The plan says by which of these moments the player needs the object (rule 12).
- Then confirm in a game frame from each of these positions: the object is in frame, and its recognisable part is not covered.
- Pass: every interactive or key object is visible by the moment the player needs it, or it is a secret the brief asks for and has a cue. No group of furnishing is hidden: report each hidden object and the share of each room's floor that a camera-side wall hides.
- Under the default reveal rule, a cover farther from the camera than the character stays opaque.
- Limit: a free line shows that the object can be seen. Whether a player notices and recognises it is a playtest question.

**V2. Clear paths.** Widen every path of the scheme to the passage width from the metrics, and test this corridor for overlapping colliders.
- Pass: no hits, or every hit is an obstacle named in the plan with its reason (story, gameplay or place).
- For each named obstacle, also test the way past it: the detour is walkable for the character's body, or the lock opens.

**V4. Neighbour logic.** There is no general script for this check. Run the neighbour test and the inhabitant test from the tests of `composition.md` on game shots, zone by zone.
- If the project tags its objects by class (fire, flammable, seat, light source), automate the unambiguous pairs: a flammable object within the fire radius, a usable object with no free space in front of it, two light sources side by side.
- Report which pairs you checked by script and which by eye.

**V5. Rows.** This check looks for natural objects that read as a row. It gives candidates only.
- Take natural objects that stand on the visible edge of a mass or apart from it. Skip man-made objects (CP7) and the fill inside a mass (CP9).
- For each object, take its nearest neighbours of the same type or size class within a short distance (default: four object widths). A candidate is a chain of three or more such neighbours that lie on one line with nearly equal gaps (defaults: the middle object is off the line by less than 15% of the gap, and the gaps differ by less than 20%). A chain of four or more is a strong candidate.
- A second candidate: inside one area, all distances from an object to its nearest neighbour are nearly equal (default: the spread is below a quarter of the mean).
- Look at each candidate in a game shot that holds the whole chain. If the player never sees the objects together, or the row does not read, it is not a defect.
- Limit: three objects on a line are common in a random scatter. A hit means "look here", not "this is wrong".

**V6. Boundary.** Flood-fill the walkable space from the player start, against collision, with all gates open and one-way links followed.
- Pass: every reached cell belongs to a named zone, and the fill reaches the outer edge of the map only through named exits.
- Also compare with the scheme: a zone of the scheme that the fill does not reach is a V3 failure.
- Fix a leak with terrain, with collision inside a mass, or by changing the scheme. Never fix it by adding a row of objects (CP17).

**V7. Safe finish.** This check applies unless the plan names a finish under threat. For the spot of the main reward and for the level exit, list what can hurt a player standing there at the moment they get there.
- Enemies: test pathfinding from each enemy's area to the spot, and compare the distance with its leash, patrol and attack range.
- Ongoing threats: projectiles in flight, waves still spawning, hazards that cover the spot.
- Pass: nothing can hurt the player there, or everything that can must be defeated or stopped before the reward or the exit unlocks.
- Limit: this checks safety only. Whether the main reward is the focus of its view is judged on a game shot (rule 13, CP2).

**V8. Dead area.** Find the part of the map that no camera position shows.
- For every walkable cell, mark the rectangle the camera shows with the character on that cell, with the real camera offset and zoom. Non-walkable cells that no rectangle covers are dead.
- If you cannot compute this, estimate: a cell farther from walkable space than half the visible frame is dead. Say that it is an estimate.
- Group the dead cells into connected pieces.
- Pass: every piece is smaller than one screen, or the plan gives the reason for it.
- Report the size of each piece, the dead share and the walkable share of the map, and the area of each zone. Compare them with the scheme.

## Scheme match

Take an overview shot, or export the zone outlines, and compare with the scheme picture: every zone is where the scheme puts it, with the planned shape and connections, and every place with an interaction stands where the scheme marks it. If the level and the scheme differ, change one of them on purpose and say which. An overview shot shows the layout. It does not show what the player sees: use game frames for that.
