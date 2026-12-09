# Top-down 2D

These rules extend the core rules (`rules-layout.md`, `rules-presentation.md`). They cover both strict top-down (a true 90° view) and three-quarter top-down (walls and fronts visible). Where the two differ, the rule says so.

In this file a room or a screen is a zone or a sub-zone in the terms of `SKILL.md`.

## T1. Walls, floors and height

**Rule.** First establish which variant the game uses.

- **Strict top-down:** walls blend into floors, and height is not visible by itself. Separate them through style: outlines or edge lines on walls, cast shadows, a tone step between floor and wall tops, and changes of scale for higher objects.
- **Three-quarter view:** height and wall fronts are visible, but tall fronts hide the space behind them (see T2).

**Check.**
- On a screenshot, every tile can be read as walkable or blocking without moving the character.
- Every height difference that matters for gameplay (ledge, pit, raised platform) is readable.

## T2. Overlap order

**Rule.**
- **Three-quarter view.** Place low objects lower on screen (closer to the camera) and tall objects higher on screen. A tall object covers what lies directly behind it.
- **Placement first.** Do not put interactive objects, pickups or passages in a spot that a tall object covers, unless they are hidden on purpose (core rule 12).
- **Reveal second.** Where the character can walk or fight behind a tall object, the object becomes transparent or is cut out while it covers the character or an enemy near the character, and only then.
- **Both views.** Roofs and tree canopies open when the character goes under or inside them. They stay closed while the character is outside, unless the reveal method of T3 shows interiors.

**Check.**
- No tall object or canopy covers an interactive object, a pickup or a passage, except those hidden on purpose and named.
- A tall object becomes transparent only while it covers the character or an enemy near the character.
- Roofs and canopies follow the reveal method of T3.

## T3. The camera shows more than the character sees

**Rule.** A top-down camera shows the player areas the character could not see in the world: behind walls, around corners, in the next room. Decide deliberately what the player may see in advance:
- everything is visible;
- the room is revealed on entry;
- fog or darkness covers it;
- vision cones are shown.

Roofs, canopies and cut-outs follow the same decision: they never show a space that the chosen method keeps hidden (core rule 12).

Use doors and windows as separate tools:
- a door blocks both movement and sight;
- a window blocks movement but not sight;
- an opening blocks neither.

**Why:** without a decision, ambushes, stealth and surprises do not work, because the player already sees everything.

**Check.**
- The reveal method is named, and it is the same throughout the game.
- Ambushes and surprises are hidden by that method, not just by the character's facing.
- Spots visible from several sides at once (open junctions) are deliberate danger spots.

T1–T3 apply to every game with a top-down or three-quarter view. T4–T9 are patterns of screen-based adventures, dungeons and overworlds. Use each one where the game has that structure, and skip it elsewhere.

## T4. The screen as the unit of design

**Rule.** Size rooms relative to the visible screen. A room usually fits one screen, or a few screens with scrolling. A room larger than the screen is deliberate, for example a boss arena or a long chase.

Give each room one role:
- combat;
- hub (several exits);
- reward (the main reward: see T7 and core rule 13);
- connector (no enemies, often an environmental hazard);
- rest or save.

A room has no more than one main mechanic. In a tile-based game, express metrics in tiles. With free movement, use world units and travel time. Express zone sizes and the area budget in screens (core rule 14).

**Why:** the screen is what the player perceives and remembers as one space, and one role per room keeps the rhythm readable.

**Check.**
- Every room has a stated role.
- In a room larger than the screen, exits and threats are announced before they leave the frame, or the camera shows them.
- Passage widths and room sizes are given in the project's units: tiles, or world units and travel time.

## T5. Several exits

**Rule.** Where the player explores (an overworld, the hub rooms of a dungeon), most screens and rooms have two or more exits, each with a purpose (core rule 2). A puzzle room, a one-way stretch or a quiet side room may have one.

**Check.** In exploration areas, dead-end screens are rare, and each has a function (core rule 7).

## T6. Safe entrance

**Rule.** There is no instant threat at a room entrance.

**Check.** Nothing deals damage at the moment of entering.

## T7. Dungeons

**Rule.**
- Run the critical path along a central axis, and put puzzles and optional rooms in side branches, so that repeat crossings of the axis stay short.
- Optional rooms, crossings and returns may disguise the critical path, so that the player feels they are choosing the route.
- Control difficulty through how far a key lies from its door.
- Before the boss, raise the stakes with a stretch of fast traversal and combat.
- The level does not end under attack: when the player takes the main reward or leaves, the boss and its helpers are defeated, locked out or out of reach (core rule 13).

**Check.**
- The critical path is known to the designer even when it is disguised.
- Encounter layouts do not repeat without variation (core rule 9).
- At the main reward and at the exit, no enemy can attack the player.
- *(playtest)* Players do not get lost while looking for the next key.

## T8. Multiple floors

**Rule.** Floors of a dungeon or building line up spatially. A hole or drop leads to the corresponding spot on the floor below, so the player can predict where they will land. Use dropping through floors as a deliberate route (to reach an isolated spot below), not only as a punishment.

**Check.**
- Every hole and drop leads to the matching position below.
- The player can tell where a drop leads before taking it, or the drop is a deliberate surprise that does not punish.

## T9. Expanding and narrowing the explorable area

**Rule.** In adventure overworlds, alternate:
- **narrow stretches** — few screens available, a clear goal;
- **expansions** — many screens open at once, freedom of direction.

Start narrow. Each expansion ends with a narrowing toward the next key goal, through gates, items or story.

**Why:** the number of areas open at once sets difficulty and pace. Veterans get freedom, and newcomers do not get lost.

**Check.**
- The opening of the game is narrow.
- Every expansion has a goal that later narrows the area.
