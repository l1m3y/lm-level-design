# Worked example: the crypt of the necromancers

Read this file when you need to see what the artifacts of stages 0–3 of `procedure.md` look like. It shows their format and depth on one small location. It is not a layout to copy: zones, counts and distances come from the project in front of you.

The project: an isometric action game. A crypt is taken over by necromancers. One location, about 100 m of critical path. No engine and no asset list were given, so the inventory lists the kinds of objects the example assumes.

## Stage 0. Asset inventory

| Role | Objects |
|---|---|
| Terrain and boundary | stone walls, railings, stairs, grates |
| Man-made kit | sarcophagi, columns, alcoves, floor slabs; small kit: urns, candles, lid fragments, bones |
| Dominants and landmarks | the priest's sarcophagus on a dais, a fresco |
| Interactive | lever, turning stones, oil lamps, chests |
| Enemies | necromancers, the dead, the ancient priest |
| Rewards | gold, a weapon upgrade, the great chest |
| Markers and light | wall torches, braziers |

| Kind of interaction | What it does | Used up | Saves progress |
|---|---|---|---|
| Chest | gives gold | yes | no |
| Locked chest and key | much gold and a weapon upgrade | the key, on its chest | no |
| Brazier | checkpoint with respawn | no | yes |
| Oil lamp | a shot drops it and sets the floor under it on fire | yes | no |
| Lever and grate | opens one grate and stays pulled | no | no |
| Turning stones | open the descent to the sanctuary | no | no |
| Necromancer and the dead | he attacks from range and raises the dead; they fall when he dies | — | — |
| Cover | blocks ranged attacks | only the priest breaks it | no |
| Ancient priest | boss; one attack breaks the cover the player stands behind | — | — |

## Stage 1. Context sheet

Mood: the player is late for someone else's ritual. Unease grows from the entrance to the sanctuary (source: story). Warm torchlight leads, cold green light marks the threat.
Key idea: "kill the necromancer, and his dead fall". The location shows it on a weak necromancer, makes it harder in the gallery and turns it over at the end: the priest kills his own necromancer and no longer depends on him.
Metrics (assumptions): scheme cell 1.5 m, character 1 m wide, doorways 1.5 m, run 4 m/s, a shot reaches 10 m, camera frame 20 × 11.25 m.
Gaps in the assets: none, the example is on paper.
Assumptions: the key of the locked chest lies on a side path, within two sub-zones of the chest. A brazier (checkpoint) stands at the start and before the hard fight.

## Stage 2. Scheme

The picture comes first in the message: `scheme.svg`, drawn by the script from `scheme.json`. The script printed no warnings. Areas, sizes in screens and lengths are from its output. Map 22 × 41 cells, one cell 1.5 m.

| Zone | Purpose and goal | Shape and size, in screens | Share | Connects to | Beat |
|---|---|---|---|---|---|
| Entrance | safe start; "look around and go in" | hall 12 × 7.5 m, 0.7 × 0.6 | 10% | vestibule | calm, an uneasy view ahead |
| Vestibule | first fight; "kill the necromancer at the door" | hall 12 × 9 m, 0.7 × 0.7 | 12% | entrance, gallery | easy fight |
| Burial gallery | test; "fight through to the lever" | long hall 12 × 21 m, 1.2 × 1.0 | 28% | vestibule, alcove, landing | hard fight, then quiet |
| Alcove | side path; "find the key" | 6 × 6 m | 4% | gallery | reward for looking |
| Landing | rest and puzzle; "open the descent" | balcony 12 × 9 m above the sanctuary | 12% | gallery, sanctuary | rest, view down, puzzle |
| Sanctuary | finale; "defeat the priest" | hall 15 × 15 m with the dais, 1.1 × 0.9, 2.25 m below the gallery | 18% | landing, dais | scene, then the peak |
| Dais | place of the sarcophagus, way to the reward | 9 × 4.5 m, 0.75 m above the floor | 5% | sanctuary, treasury | resolution |
| Treasury | reward and exit; "take the chest and leave" | room 9 × 7.5 m | 8% | dais | quiet |

Events of the critical path, with the numbers of the picture. Only what the player must do:
1. Entrance: safe, a brazier. Fresh corpses are seen through the doorway.
2. First fight: a weak necromancer raises one corpse.
3. Fight at the sarcophagi: a necromancer and two dead.
4. A lever opens the grate to the landing.
5. Rest: a brazier. The hall with the sarcophagus is seen below.
6. Three stones are set by the fresco and open the descent.
7. Scene: a necromancer raises the priest, and the priest kills him. Then the fight with the priest.
8. Exit from the crypt.

Optional objects, drawn without numbers: a chest at the far end of fight 3; a locked chest on the landing, right behind the grate; its key in the alcove, at the end of side path A, in the colour of the locked chest; the great chest in the treasury.

| Beat | What the player decides | What tells them so | Cost of a mistake |
|---|---|---|---|
| First fight (2) | hit the dead man or go for the necromancer | a green thread from the necromancer to the corpse; the dead man falls with him | a longer fight; respawn at the entrance |
| Fight at the sarcophagi (3) | rush the necromancer or deal with the dead first | he stands at the far wall, the dead between him and the entrance | damage; respawn at the entrance, about 18 m back |
| Stones (6) | the order of the three stones | the fresco on the same wall, in one frame | none, the player tries again |
| Fight with the priest (7) | which cover to use and when to leave it | the priest swings at a cover before he breaks it | damage; respawn on the landing, the descent stays open |

Terrain and boundaries: walls on every outer side and between halls. A 2.25 m ledge with a railing runs along the gallery and the landing above the sanctuary: the hall is seen, the player cannot jump. One staircase 6 m long leads from the landing down to the sanctuary. The dais is 0.75 m high, with steps. No masses, no dead area.

Paths:
- Completion: open the grate with the lever, open the descent with the stones, defeat the priest, leave the crypt.
- Critical path: entrance → vestibule → gallery → landing → stairs → sanctuary → dais → treasury. 93 m: about 4.7 screens, 23 s of running without the fights. No other route.
- Side path A: from the gallery into the alcove for the key, 6 m one way.
- Locks: grate to the landing → lever (4) → the necromancers locked the way to the sanctuary. Grate of the descent → stones (6) → the old defence of the crypt. Slab behind the sarcophagus → the priest's defeat (7) → the tomb opens when he is laid to rest. Locked chest → key from the alcove → optional.
- State that can be lost: none. The lever stays pulled, the stones stay turned, the key is spent only on its chest.
- Finish: the fight with the priest is the climax and the last significant beat. The slab opens only after his death, so nobody attacks the player at the great chest and the exit.

Landmarks and previews: the sarcophagus on the dais is the landmark of the location, seen from the landing through the railing. The grate to the landing and the locked chest behind it are seen from the gallery. The slab behind the sarcophagus is in view during the whole fight.

Scheme check:
- Rule 1: every fight area fits one screen (the largest takes 1.0 × 0.8), and no two fights fit one screen whole.
- Rules 2–5, 7–10, 14: pass on the scheme. No loops: the location is small and linear, with one side path.
- Rule 13: the rewards are spread along the route: gallery, landing, treasury.
- I2, I3, I5, I8: the higher floors lie farther from the camera than the sanctuary, so the stairs lead down toward the camera, open and in view from the landing. The halls run along the screen diagonals, the boss hall fits one frame, and the way forward goes through far walls.
- Staging: every place follows the principles. Invariants V3, V9, V2, V6, V7 and V8 hold on the scheme.
- To verify at blockout: the sarcophagus is seen from the landing; the dais does not hide the slab; the lever and the grate are in one frame.

## Stage 3. Zone sheet: Burial gallery

Once for the location, the cues: reward = a gold glow on a bound chest. Danger = cold green flickering light. Interactive = brass under a spot of warm light, on a far wall. Path marker = a pair of bright torches beside the way forward. Checkpoint = a brazier, never used as decoration.

Purpose for the player: a test. Goal: "fight through to the lever".
Function in the world: the burial hall of the old order, where the necromancers now raise the dead → rows of sarcophagi, urns with offerings, the place of the rite → sarcophagi at the long walls, urns at their feet and in the corners, the aisle and the rite in the middle.
Order: the man-made layer is strict and symmetrical: sarcophagi along the walls at an even step, columns in pairs. No natural layer. Disorder only where the necromancers worked: at two opened sarcophagi and at the place of the ritual.
Boundaries: the left long wall is a far wall and faces the camera: torches, and the opening of the alcove (1.5 m wide, the side path to the key). The far end wall faces the camera: the grate to the landing (the way forward) and the lever. The right long wall is on the camera side and low: nothing interactive, no torches; its last 3 m are a railing above the sanctuary (a preview). The entrance wall is on the camera side and low: the doorway from the vestibule.
Paths: an aisle 3 m wide along the axis of the hall, from the doorway to the grate, with no colliding object in it. The side path leaves the aisle to the left.
Entrances and usable objects: doorway → aisle; alcove → aisle; grate → aisle; lever → clear floor at the far wall; chest → clear floor at the left wall.
Key views: at the entrance and at the first pair of columns. From the entrance the far wall is outside the frame, so the zone has two.
Dominant: from the entrance, the opened sarcophagus on the right under the hanging lamp (contrast of colour and of motion). From the columns, the necromancer in a ring of candles before the grate; after the fight, the grate between two bright torches.
Object kit: large: 7 sarcophagi, 4 columns, the grate. Medium: chest, lever, oil lamp, 8 wall torches, 2 shifted lids. Small: about 9 urns in three pockets, 7 candles, fragments and bones.
Story details: five sarcophagi are closed and dusty, and the two nearest the entrance have whole urns with offerings. Two are opened: the lids are shifted, the urns are broken, green light comes from inside. This is "before and after" in one frame.
Guidance: bright torches beside the grate, a torch over the lever, a dim torch deep in the alcove. The aisle is lit.
Encounter: the necromancer stands in the aisle, 16.5 m from the entrance. Two dead lie in the opened sarcophagi, on the right at 11 m and on the left at 14.5 m. They rise when the player passes the first columns. Cover: two pairs of columns beside the aisle, at 6 m and at 10 m. The oil lamp hangs over the aisle at 13 m, and its fire does not reach the columns. The player enters through the doorway and walks the first 3 m outside the fight area.
Rewards: a chest at the left wall, 17 m from the entrance, behind the last sarcophagus, with a gold glow. The player sees it from the second columns, with the enemies already in view.
Walls and corners: sarcophagi and torches along the left wall, the grate and the lever on the far wall, urns in the corners at the entrance; the low right wall carries the railing.
Secrets: none.
Key objects: the lamp and the opened sarcophagus, on entering. The alcove opening, the necromancer, the grate and the chest, on the approach from the first columns. The lever, in one frame with the grate.

Placement. Distances are from the entrance along the hall. Left and right are as seen from the entrance.

| Object | Count and class | Position |
|---|---|---|
| Closed sarcophagi | 5, large | against the long walls, long side along the wall: left at 4.5 and 8 m, right at 4.5, 8 and 14.5 m |
| Opened sarcophagi | 2, large | right at 11 m, left at 14.5 m; the lid is shifted toward the wall and rests on the floor |
| Columns | 4, large | in pairs beside the aisle, at 6 and at 10 m, 2 m from the axis |
| Oil lamp | 1, medium | over the axis of the aisle at 13 m |
| Necromancer and candles | 1 enemy, 7 small | on the axis at 16.5 m; candles in a ring of 1 m radius, without collision |
| Chest | 1, medium | at the left wall at 17 m, facing the aisle |
| Lever | 1, medium | on the far wall, 3 m to the right of the grate |
| Torches | 8, medium | left wall at 2.5, 6, 9.5, 13 and 18.5 m; far wall beside the grate and over the lever |
| Urns | about 9, small | three pockets: at the two sarcophagi nearest the entrance (whole) and at the opened ones (broken) |

Two typical mistakes:
- **The lever on a camera-side wall.** It is put on the right wall beside the grate, "closer to the path". That wall faces away from the camera and is cut away, so the lever shows no face and the player finds it by accident (V1, I1). Fix: the lever goes on the far wall, in one frame with the grate, with a torch over it.
- **Urns along every wall at an even step.** One urn stands at each sarcophagus and in each corner, "so the hall is not empty". The objects fill space and tell nothing (rule 11), detail is spread evenly (CP5), and the opened sarcophagi no longer differ from the closed ones. Fix: three pockets only, whole urns at the entrance and broken ones at the opened sarcophagi.

Sheet check: every object of the kit is in the asset inventory. Every opening has a purpose. Rules 6, 11, 12 and 13 pass on the sheet, with I1: everything interactive stands on a far wall or on open floor. CP1: nothing with collision stands in the aisle. To verify at blockout: the lamp and the opened sarcophagus are in the frame at the entrance; a shot reaches the lamp from the first columns; the necromancer cannot hit the strip at the entrance.
