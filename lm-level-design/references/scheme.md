# The scheme: data and picture

Read this file at stage 2 of `procedure.md`.

The scheme is kept as data. A script turns the data into a picture, into numbers and into warnings. You decide the layout. The script shows it and checks that it can work.

## The loop

1. Write `scheme.json` beside the plan.
2. Run `python3 scripts/scheme_svg.py scheme.json scheme.svg` (the script is in this skill; on Windows the command is `python`).
3. Read what it prints. Change the data until no warning is left, or say why a warning stands.
4. Send the picture to the user, and take the areas, the sizes on screen and the path lengths for the tables from the output.

- Never show the scheme as a grid of letters: it cannot be read. If you cannot run the script, write the SVG yourself to look the same. If no file can be written at all, draw boxes with zone names and arrows for the paths.
- If the level is built by a script, generate it from the same data, so that the scheme and the level cannot drift apart.
- If the user wants to move things by hand, offer a board file (draw.io or Excalidraw) with one labelled shape per zone. After their edits, update the data from it and redraw.

## The data

```json
{
  "title": "Crypt on the hill",
  "notes": ["The hall lies lower than the gallery and nearer to the camera"],
  "view": "isometric",
  "scale": {"cell": 2, "unit": "m"},
  "camera": {"width": 8, "height": 4.5},
  "borders": "walls",
  "grid": ["aaaa  cc", "aaaa==bb", "aaaa==bb", "    bbbb"],
  "zones": {"a": {"name": "Gallery", "level": 2}, "b": "Hall", "c": "Vestry"},
  "terrain": {"=": {"name": "Stairs", "kind": "path"}},
  "objects": [{"at": [6, 0], "kind": "lock", "label": "Grate of the vestry"},
              {"at": [3, 0], "kind": "optional", "label": "Chest"}],
  "paths": [{"name": "Critical path", "steps": [
      {"at": [0, 1], "text": "Start: the hall is seen from above", "kind": "safe", "area": [0, 0, 3, 2]},
      {"at": [3, 1]},
      {"at": [6, 3], "text": "Fight with two cultists", "kind": "fight", "area": [4, 3, 7, 3], "opens": [[6, 0]]},
      {"at": [7, 0], "text": "The relic: the end of the level", "kind": "reward"}]}]
}
```

`at` is [column, row], counted from 0 at the top-left cell. Write every text of the picture in the user's language and in the words of a player, with no names from the engine or the code. When that language is not English, give every heading in `strings` and every kind of event in `legend` in it too: the script lists the ones still in English. Keep `notes` to the scale and the orientation of the picture. A zone name is a plain name, with no letter or number in front. `colors` sets zone colours.

## What the data says

**1. The grid.** One character per cell: a zone or a piece of terrain. A space is outside the map. Make the grid 30 to 80 cells wide, and give the size of a cell in `scale`. Terrain kinds: `cliff`, `mass`, `water`, `wall`, `building`, `void`, and `path`, the only kind that can be walked on (a road, stairs, a bridge, a gap the player jumps).

**2. Boundaries.** Movement stops at terrain, at a ledge between two heights, and at a wall. With `"borders": "walls"` (interiors) every border between two zones and every outer side is a wall. With `"borders": "open"` (the default, outdoors) none is. Exceptions go by pairs of zone characters: `"open": ["ab"]`, `"closed": ["cd"]`. A passage through a wall is an object in the cell at that wall: a `lock` (a door, a gate, a grate) or a `door` (an open passage). In the isometric view, give `"walls": {"height": 2}` (in cells) when camera-side walls stand at full height and fade only near the character: the script then shades the floor they hide (I1).

**3. Heights.** A zone has a `level`, in cells. Only stairs join two heights: terrain of kind `path` between them. In the isometric view, put a higher floor farther from the camera than the lower floors next to it (I2). A `void` is a pit: it is drawn as a dark hole, and indoors the walls go round it. A `oneway` object marks a drop the player may take. A raised or sunken floor that covers nothing stays on the same picture. Floors that lie one above another get one data file and one picture each.

**4. Paths and events.** The scheme shows where things happen, not what stands there. Every marker has one meaning.
- An event is a step of a path that has a `text`: a place where the player must do something to go on. Write what happens there. A view, a preview or a landmark is not an event: the player does nothing there. A step without a `text` only bends the route.
- Events are numbered in the order the player meets them: 1, 2, 3 on the main path, and a letter for each further path (A1, A2), unless it sets `"continues": true`.
- The colour of an event is its `kind`: `safe` (the start, a checkpoint, a rest), `fight`, `puzzle` (a mechanism or a puzzle), `scene`, `reward` (one the player must take), `exit`.
- An event that takes space (a fight, a safe space, a puzzle that fills a room) has an `area`: a rectangle of floor, [column, row, column, row]. Its `at` is where the player enters it. The area is the floor the encounter really takes, not the whole room: the floor at the doors stays outside it. An event at one spot (a lever, a switch) has no area and fills one cell.
- A black box is a `lock`. Name it in the `opens` of the event that opens it: the box then carries that number.
- A diamond is a `landmark`.
- An interactive object the player may skip (a chest, a shop, a secret) is an object of kind `optional` with a `label`. It is drawn without a number, and the path line does not have to visit it: a side path that leads only to such an object ends on it, with no event. The `label` names the kind of thing (Chest) and is the same for every object of that kind. Objects that depend on each other (a locked chest and its key) get the same `link`: they share a colour.

Nothing else is drawn. Who and what stands inside an encounter (enemies, cover, hazards, hints) is decided in the zone sheet, not on the scheme.

**5. View and camera.** `"view": "isometric"` turns the plan the way the screen shows it: +column runs down-right and +row down-left, so the top-left corner of the grid is the top of the screen. Set `"iso": {"mirror": true}` if the project has it the other way round, and `"ratio"` to the sine of the camera pitch (0.5 for classic 2:1 tiles). Far walls are drawn raised, and camera-side walls dashed. `camera` is the size of the screen in cells, drawn under the map at the same scale. In 2D it is the viewport divided by the zoom and by the pixels of a cell. For an orthographic 3D camera the height is the camera size divided by the size of a cell, and the width is the height times the aspect.

## What the script checks

It prints a warning when:
- two steps of a path cannot be joined: a wall, a ledge or a gap is in the way;
- a zone lies in separate pieces or has no passage;
- a lock is opened by nothing;
- an event has no kind, or the data holds an object the scheme does not draw;
- an area leaves the floor or covers two heights, or a safe event lies inside the area of a fight;
- in the isometric view, a higher floor on the camera side hides a part of a zone, a stretch of a path, an event, a lock or an optional object (I1, I2);
- an event stands outside its own area;
- the start, an event at one spot or an optional object stands in the shade of a camera-side wall;
- two encounters stand in one screen together, or two optional objects with the same label are seen together;
- the texts of the data are not in English, but headings of the picture still are;
- a `link` joins one object only;
- the camera is missing.

It also prints the size of each zone and of each area against the camera frame, and the share of each zone that a higher floor hides from the camera: use these numbers for rules 1 and 14 and for I1.

A scheme without warnings is connected and bounded. Whether it is a good level is decided by the rules of stage 2, not by the script.
