# lm-level-design

A skill for Claude that teaches an agent to build game levels the way a level designer would. It covers games seen from above: top-down, three-quarter and isometric views, in 2D and 3D. Version 1.0.0.

It was written by a level designer. Its rules grew out of reviewing levels the agent had built, and the final version was checked in blind comparisons against what the agent does without the skill.

## Why it exists

Ask an agent to build a room or a location in an engine and it will manage: walls stand, enemies spawn, the level can be finished. A designer still sees what is wrong at a glance. The lever hides behind a wall. The reward can be taken without meeting its guard. The room is called a prison and has no cells. Furniture stands the way nobody would ever put it.

The skill closes exactly these gaps. It does not turn the agent into an artist. It removes the mistakes that stop a level from reading and playing well.

## What it does

- **A small place (one to three rooms).** A short procedure: first answer what this place is and who uses it, then build it whole, look at the frame as the player would, fix it, and check it with a script.
- **A whole location.** Staged work: asset inventory, context, scheme, zone sheets, blockout, dressing, verification. A script draws and checks the scheme, so layout mistakes show up before anything is built.
- **What the model does not do by itself.** Everything the player needs is visible from the normal camera. A mechanism stands aside from the path. The player meets the guard before the thing it guards. The reward stands in calm and in plenty. Every room has a function you can name.
- **Review.** Given a screenshot, a sketch or a brief, the skill produces critique along the same lines.

## Examples

The same task, built by the same agent. Left: without the skill. Right: with the skill.

A pair of rooms:

![A pair of rooms built without the skill and with it](examples/pair-rooms.jpg)

A full level:

![A full level built without the skill and with it](examples/pair-level.jpg)

The screenshots use the KayKit Dungeon and KayKit Adventurers asset packs by Kay Lousberg (CC0). The packs are not part of this repository.

## What the measurements showed

Every comparison was blind: the author ranked the results without knowing which version made which. The builder agent and the tasks stayed the same; only the skill changed. The unit of testing is a pair of rooms with the passage between them.

| Comparison | Result |
|---|---|
| An early, longer version against the agent with no skill, 4 room pairs | the skill won 1 of 4 and lost on furnishing in 3 of 4 |
| Shortened version against the agent with no skill, the same 4 pairs | first place with the skill in 4 of 4 |
| The same version on three new pairs | first place with the skill in 3 of 3; 11 of 12 head-to-head comparisons went to the skill |
| The same version on two full levels | the author chose the skill on both |

The first row is there on purpose. The early version was longer and made levels worse than the agent alone: rooms came out empty. The skill started to help after it was cut down.

On the new pairs the author accepted 9 rooms of 12 with minor fixes when the skill was used, and 6 of 12 without it.

The cost: a pair of rooms takes about one and a half times longer to build with the skill, and a full level about twice as long.

## What it does not do

- It does not replace a designer's eye. A quarter of the rooms still need rework.
- It does not fix small placement details: a plate that is not in front of a chair, a shield over a banner, objects pressed together. The rules for these exist, and the result does not change.
- It is not meant for side-view platformers, procedural generation or open worlds. For a free 3D camera it gives only the general rules.

## Installation

Copy the `lm-level-design/` folder into `.claude/skills/` of your project or into `~/.claude/skills/`. The skill turns on by itself when the conversation is about a level, a location, a map or object placement.

The scripts need Python 3. `scripts/scheme_svg.py` turns a location scheme into a picture.

## Known issues

- In the isometric view the wall nearest to the camera is often lowered or replaced by a railing so that the room can be seen. The author considers this a crutch. A variant with a full wall and a deeper room won on room pairs but did not pass the check on a full level, and is not part of 1.0.0.
- A lever, a pressure plate or a potion on the floor often stands flush against a wall.
- A place is not broken down into the rooms it consists of in its world: a prison may have cells with no way in.
- One room may mix several uses: a ritual, a dining hall and a dormitory.
- Railings and stairs end without posts, and a change of floor material is left uncovered.
- The strict top-down view is tested less than the isometric one.

## What is in the repository

```
lm-level-design/   the skill itself: SKILL.md, references/, scripts/, SOURCES.md
examples/          screenshot pairs "without the skill / with the skill"
README.md          this file
LICENSE            MIT
```

## License

MIT. See [LICENSE](LICENSE).
