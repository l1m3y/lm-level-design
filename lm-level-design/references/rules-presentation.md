# Presentation rules

Read this file before writing the short plan or the zone sheets (stage 3 of `procedure.md`) and when reviewing how a location reads: visual language, story in the environment, visibility, rewards.

Contents:
- 6 Visual language and readability
- 11 The environment tells the story
- 12 Visibility and camera
- 13 Rewards

Rules C1, C2, 1–5, 7–10 and 14 are in `rules-layout.md`. Rule numbers are stable: other files refer to them as "core rule N".

---

### 6. Visual language and readability

**Rule.** Same function, same recognisable cue. Different cue, different function. Fix one cue for each category: walkable, not walkable, interactive, destructible, dangerous, path marker, reward. A cue may combine several channels (colour, shape, effect, sound), and an important one should (rule 13). An object that belongs to two categories, such as a dangerous interactive, shows both cues. An object's form may vary between zones, but its cue does not (as with markers in rule 5). Reduce detail around important things. Characters contrast with the environment.

**Why:** the player learns the language once, and a broken language feels like deception.

**Check.**
- Each category has a cue, and it is written down.
- Decoration does not look interactive or like a marker: no prop that looks like a chest, a pickup or a checkpoint is used as decoration.
- Danger is recognisable before contact.
- There are no invisible walls where the space looks walkable. Passages do not look like dead ends, and dead ends do not look like passages.
- **Squint test:** on a blurred greyscale screenshot, the eye lands on the goal and the path. This shows that they stand out, not that the player understands them.

### 11. The environment tells the story

**Rule.** Place details so that the player can work out for themselves what happened here, who lives or lived here, and what has changed. Details agree with the story and the function of the place (C1). Techniques:
- traces of events;
- cause and effect in one frame;
- "before and after";
- signs of how the space is used;
- traces of the player's own actions.

**Laid out by use.** A place is arranged the way its users would arrange it. Where people sleep, store things or hold a rite, nobody walks through: such a function sits in a room or a pocket off the route, and the route passes by it or ends there. A change of floor or ground material follows the architecture (a room, a platform, a step, a niche) and covers the whole of it. It is never a patch laid under a piece of furniture.

**Why:** a story the player pieces together is remembered better than one that is told.

**Check.**
- In every zone, objects answer "what happened or is happening here".
- A lived-in or ceremonial place is not a through-passage. A floor material changes at an architectural border, not as a patch under furniture.
- Every object has a use that a person of this place could name. Walls and corners are not bare: each carries something of the place or is a passage.
- No scene promises the player an interaction that does not exist. Traces of what other characters did are fine.
- Story details do not cover path markers or break the visual language (rules 5 and 6).

### 12. Visibility and camera

**Rule.** The player always sees their character, nearby threats and the spot they are about to step or jump to. A drop the player can fall into shows its bottom: a lower floor, a hazard, water. A hole into nothing reads as the edge of the map. At the normal camera position, with every wall standing as it does while the character is not next to it, nothing the player must see is occluded: the floor of the path, the passages, the interactive and key objects, and the furnishing that makes a room read as its place (V1). Only a secret that the brief, the user or the project asks for is hidden. Give it a cue: an effect, a sound, a visible part of it, a path that leads to it. An object needed for progress always has a cue (rule 8). Solve visibility by layout: where things stand, how deep a room is, which wall holds the passage. Transparency and cut-outs do not make a layout pass. They reveal only what stands between the camera and the player character. What the player may see of a space the character has not entered is a decision of the project (for top-down, see T3). The default is: such a space stays hidden, and what is behind a wall farther from the camera is not shown. Transparency and cut-outs never show more than that decision allows. For each key place, decide what must be in frame: goal, path, puzzle or threat. For each key object, decide by which moment the player needs it: on entering the room, or on the approach. The solutions depend on the projection.

**Why:** a mistake the player could not foresee feels unfair, and an object the player cannot see does not exist for them.

**Check.**
- Every interactive or key object is visible by the moment the player needs it (from the room entrance, or from the approach to it), or it is a secret the brief asks for.
- With every wall standing, the furnishing of each room is in view: no group of it stands behind a camera-side wall or a tall object.
- Every hidden object that is needed for progress has a cue the player meets on the path.
- For each key place, what must be in frame is written down.
- No object hides the character completely. Where occlusion can happen, there is a silhouette, transparency or cut-out.
- Under the default reveal rule, nothing farther from the camera than the character becomes transparent.
- Nearby threats are not hidden by decoration.
- Every drop inside the play space shows where it leads.
- The landing spot is visible before the jump. A blind jump is allowed only as a deliberate decision, with its safety signalled.

### 13. Rewards

**Rule.**
- **Communicated.** The player learns that a reward exists before spending effort on it (rule 4) and recognises it as a reward on sight.
- **In focus.** The main reward is the focus of its view, and the space around it supports it: the composition leads the eye to it with lines, light and framing (CP2, CP11–CP14). It stands in plenty: the wealth of the place (gold, trophies, offerings) lies around it in view, not behind it. Build it from several objects, for example a pedestal, a light and a frame of surrounding objects, and support it with effects: glow, particles, motion, sound.
- **Whole.** Every reward reads as one unit.
- **Staging follows value.** A minor reward gets the reward cue only. The main reward gets the full staging.
- **Proportionate.** The value of a reward matches the effort it takes.
- **Threat before reward.** A reward does not pull the player into a fight they have not seen: it stands past the guards (staging, `SKILL.md`).
- **Spread out.** Rewards are spread along the route and not bunched in one place, so that each stretch of the location has something to reach for.
- **Safe finish.** When the player takes the main reward or the level ends, no enemy is attacking them (V7): the reward stands in its own space after the last fight, it is locked until the fight is over (rule 8), or the reach of the enemies ends before it. A finish under threat (a chase, an escape) is a deliberate decision and is named.
- **Told apart.** A reward, a danger and an interactive object each read as what they are, by more than colour alone. Decoration does not look like any of them.

**Why:** a reward that the player cannot see or recognise does not motivate, and a level that says "completed" while an enemy is still hitting the player feels broken.

**Check.**
- Every reward is visible or announced before the effort.
- On the way to each reward, the player sees every threat that guards it before reaching the reward.
- Rewards are spread along the route: no two stand together while a long stretch has none, unless that is deliberate.
- The main reward is the dominant of its view, the composition of the space leads to it, and it is staged from more than one element with an effect.
- No decoration looks like a reward, a danger or an interactive object.
- The wealth around the main reward is in view from the approach.
- At the main reward and at the level exit, no enemy can reach or hit the player at the moment the player gets there: the enemies are defeated, locked out or out of reach. A finish under threat is named as deliberate.
