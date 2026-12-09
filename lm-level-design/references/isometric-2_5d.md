# Isometric 2.5D

These rules extend the core rules (`rules-layout.md`, `rules-presentation.md`).

In this file a room, an arena or a screen is a zone or a sub-zone in the terms of `SKILL.md`.

## I1. Occlusion and foreground

**Rule.**
- **Layout first.** A camera-side wall that stands at full height hides a strip of floor behind it, about as deep as the wall is high. A far wall hides the same strip in the room behind it, and a tall object hides what stands behind it. Nothing the player must see stands in such a strip: not the start, the floor of the path or a passage, not an enemy, an interactive or key object or a reward, and not the furnishing that makes the room read as its place. All of these go on the far walls, which face the camera, and on the floor in front of the strip.
- **Size the room for it.** A room is deep enough to show its path and its furnishing in front of the strip. Where it cannot be, the camera-side wall there is low or absent in the geometry itself.
- **A fade is not a layout.** A wall that fades or is cut away near the character still hides its strip from everywhere else. Judge visibility with every wall standing.
- Place low objects closer to the camera and tall objects farther from it. The same holds for floors (I2): a higher floor on the camera side hides a strip of the lower floor behind it, and the strip grows with the difference in height. Where such a floor is a named exception, keep fights, key objects, stairs and everything the player must see out of that strip.
- **Reveal second.** Geometry becomes transparent or is cut out only when it stands between the camera and the player character. The same reveal may uncover enemies and interactive objects in the space the character is in.
- **Do not reveal what is behind.** By default, a wall farther from the camera than the character stays opaque when the character walks up to it, and the space behind it is hidden until the character enters it. A project that shows the whole map (for example a tactics game) sets its own reveal rule (core rule 12).
- With a fixed camera, foreground elements may frame the scene only outside the walkable space.
- A player-rotated camera is an alternative, but then the composition must work from every angle.

**Why:** the player cannot move the camera to look behind a wall. A lever behind a camera-side wall does not exist for them.

**Check.**
- With every wall standing, nothing the player must see stands in the strip behind a camera-side wall or behind a tall object: no path floor, passage, enemy, interactive or key object, reward or group of furnishing. Only a secret the brief asks for is excepted.
- Under the default reveal rule, a wall farther from the camera than the character stays opaque when the character stands in front of it.
- In the space the character is in, no character, enemy or interactive object is completely hidden.
- The player character is in plain view at the start, with no wall faded to show it.
- On the scheme, the script shades that strip when the height of the walls is given, and warns when a large part of a zone lies in it.
- No fight area and no key object lies in the strip that a higher floor on the camera side hides. On the scheme, the script reports each such case.
- No foreground element overlaps walkable space.

## I2. Height readability

**Rule.** An orthographic camera has no parallax, so height has to be drawn in. Mark height differences with:
- visible side faces and drop edges;
- shadows;
- a change of tone per level.

**Higher is farther.** By default, a higher floor lies farther from the camera than the lower floors next to it, so it also sits higher on the screen. A way down then leads toward the camera, and a way up leads away from it. A higher floor on the camera side of a lower one hides part of it (I1): this is a deliberate exception, and it is named.

Mark the ways up the same way everywhere (core rule 6). Give ramps a gradient and a slope that eases in and out. For multi-level spaces, show which level the player is on: a cutaway of upper levels, transparency or an indicator.

**Check.**
- From a screenshot, the height level of every object and every place where the player can climb can be determined without ambiguity.
- On multi-level maps, the player's current level is always readable.
- No floor is partly hidden by a higher neighbouring floor on its camera side, and no stairs go down away from the camera behind the floor they leave, or the exception is named. On the scheme, the script reports each case.

## I3. Axes, layout and movement

**Rule.**
- Run walls and corridors along the screen diagonals of the grid.
- A wall parallel to the screen's horizontal hides everything directly behind it. Do not put doors, passages, interactive objects or furnishing there (I1).
- Align corridors with the directions the control scheme makes easy. Check how the movement keys or the stick map to the grid: where a direction needs two keys at once or a precise angle, avoid long precise paths in it.
- Keep one camera angle through the game. The classic isometric angle is a safe default: an unusual angle is tiring to play.

**Check.**
- No door, passage, interactive object or furnishing is hidden behind a horizontally aligned wall.
- Paths that need precision run along the directions that are easy to input.

## I4. Orthographic hiding: deliberate only

**Rule.** Orthographic projection makes it easy to hide things behind geometry: no parallax gives the hidden path away. Use this deliberately for secrets. Never leave in such a spot anything the critical path needs, or any interactive object that is not hidden on purpose (core rule 12).

**Check.**
- Every space hidden by projection is hidden on purpose.
- The critical path does not run through spaces hidden by projection.

## I5. Arenas and openings

**Rule.** The shape and size of an arena follow the mechanics and progression:
- walls around an arena allow knock-back damage and forgive mistakes;
- by default, arena size grows with difficulty;
- if the arena is surrounded by a hazard, enemies have a way to cross it, unless stranding them is the point.

The width of openings decides the encounter: wide openings let the player be surrounded, and narrow doors create chokepoints. By default, do not place doors next to each other.

The level does not end under attack: at the main reward and at the exit, the enemies of the arena are defeated, locked out or out of reach (core rule 13).

**Check.**
- The shape of every arena is justified by a mechanic.
- Opening widths match the intended encounter: surround or chokepoint.
- At the main reward and at the exit, no enemy of the arena can attack the player.

## I6. Compose the key frames

**Rule.** A fixed camera angle makes the game frame a picture.
- With a fixed frame (one room per screen), every screen is a key view.
- With a camera that follows the character, the key views are the frames at the points of decision: a room entrance, a fork, the approach to a goal.
- Apply CP2, CP5 and CP11–CP14 from `composition.md` to each key view.
- Judge detail from the in-game camera, not from an overview render.
- In places the player returns to, add small narrative details.

**Check.**
- Every key view has a defined focus.
- Detail has been checked from the in-game camera.

## I7. Tactical grid clarity

This rule applies only to turn-based tactics on a grid. The test projects of release 1.0 did not exercise it.

**Rule.**
- The state of every tile is readable at a glance: walkable or not, hazard, height, occupied, threatened. If a feature cannot be shown clearly, cut it.
- Show what the rules of the game let the player know about the next turn, and no more. A game with a full forecast shows every coming attack. A game with hidden orders does not.
- Where two levels overlap on screen (a bridge over a floor), the player can tell which tile they are pointing at and can choose either.

**Check.**
- For any tile, the player can tell its state without opening a menu.
- What the player sees about the next turn matches what the rules let them know.
- Each of two overlapping tiles can be selected.

## I8. Direction of passages

**Rule.** A passage that leads down the screen, toward the camera, reads worse than any other. Its door sits in a camera-side wall, so the door shows no face and the wall hides the opening.
- Lead the critical path through the far walls: up-left and up-right. A passage of the critical path is not put in a camera-side wall that stands at full height.
- Use both diagonals and let the route turn. Screens are wide: a route that only climbs wastes the width.
- A passage down the screen is for a return, a loop, a side room, or a route that cannot go another way. There the camera-side wall is low or absent in the geometry, so that the opening, its threshold and the floor beyond it are in view with no fade.
- Behind every passage there is a landing in view: free floor where the character stands and sees what comes next.
- A way down to a lower floor is the expected case of a passage down the screen: the lower floor lies nearer to the camera (I2). Make it an open flight of stairs with no wall on its camera side, so that the stairs and the floor below are in view from the top.

**Why:** in an isometric view the far walls face the camera, and the camera-side walls show their backs. An exit ahead on the way up is open to the player. An exit on the way down is not.

**Check.**
- No passage of the critical path sits in a camera-side wall that stands at full height. An open way down to a lower floor is not counted here.
- Each passage down the screen is in view from inside its room with every wall standing.
- Behind every passage the landing is in view.
- The route uses both diagonals. It is not one straight climb.
- On the scheme picture in the isometric view, a passage down the screen is an opening in a camera-side wall: these walls are drawn light and dashed. Check each such opening against this rule.
