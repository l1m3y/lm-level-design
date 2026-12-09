# Output templates

Use the template of the current stage or mode. Drop the lines that do not apply at this scale. The short procedure for a small place needs no template: its steps in `SKILL.md` name what the plan and the report hold.

## Asset inventory (stage 0)

```
| Role | Available objects | Gap and workaround |
|---|---|---|
Roles: terrain and boundary / man-made kit / natural kit / dominants and landmarks /
interactive / enemies and hazards / rewards / markers and light

Kinds of interaction: kind → what it does → used up or not → saves progress or not
```

## Context sheet (stage 1, the first message to the user)

```
Mood: … (source: story / place / genre)
Key idea: … | none
Metrics: … | assumptions: …
Play time, if the brief sets one: what fills it (path, encounters, puzzles), counted for one pass without failures or retries, whatever form they take in the genre
Gaps in the assets: gap → workaround
Assumptions: decisions that neither the brief, the project's content rules nor the staging principles give

Questions, if any.
Ask for approval or changes.
```

## Scheme (stage 2, the second message to the user)

```
## Zones
Map size: … Scale: one scheme cell = …
| Zone / sub-zone | Purpose and goal (action + target) | Shape and size, in screens (from the script), and what the size comes from | Connects to | Beat (activity, intensity) |
|---|---|---|---|---|

## Significant beats
Beat → what the player decides or does → what tells them so → what a mistake costs and how they recover

## Terrain, boundaries and masses
| Element (water, cliff, change of level, wall, fence, mass) | Job (stops movement / frames a path / closes an edge / surrounds a place / hides / backdrop / landmark) | Depth | Dead area and its reason, if any |
|---|---|---|---|
Outer sides and borders between zones: side → what stops movement there

## Paths
Completion conditions: what the player must do to finish
Critical path: entrance → … → goal (ordered list of zones). Length (from the script): … screens or seconds of travel. Other valid routes: …
Side paths and loops: each with its length
Gating: lock → key → justification
State that can be lost, if any: change (key spent, door closed, block pushed, one-way drop) → how the player recovers
Finish: where the main reward and the exit are → what keeps enemies from attacking the player there

## Places with an interaction
| Place or object | Zone | Staging principle or content rule of the project it follows, or the departure and its reason |
|---|---|---|
Story scenes: scene → zone → the space it needs

## Landmarks and previews
What is seen, and from where

## Picture
scheme.svg, drawn from scheme.json (references/scheme.md). Put the picture first in the message.

## Scheme check
Rules 1–5, 7–10, 14, the projection rules that shape the layout, the staging principles and invariants V3, V9, V2, V6, V7, V8 → ok / fixed / open
To verify at blockout: the checks a scheme cannot show

Ask for approval or changes.
```

## Zone sheet (stage 3, one per zone)

```
## Zone: <name>
Purpose for the player: …
Function in the world: who uses this place and for what → the set of objects that makes it read as that → what stands at the walls, in the corners and in the middle
Order: man-made layer … / natural layer …
Boundaries: how each boundary from the scheme is dressed, openings and what each is for
Paths: where they enter and leave. Obstacles on a path, if any → reason (story / gameplay / place)
Entrances and usable objects: entrance side → the path it joins
Dominant: what, where, how it contrasts with its surroundings
Object kit: object × count, by size class (large / medium / small)
Story details: what happened here → which objects show it
Guidance: markers, light, landmarks seen from here
Encounters: for each one, where the player enters, then in the order of approach: rest point, guards and their posts, cover and hazards, what they guard
Rewards: reward → staging → how the player learns of it
Walls and corners: what each one holds
Secrets the brief asks for, if any: object → cue
Key objects: by which moment the player needs each one (on entering / on approach)
```

Once for the location: the cue of each category (core rule 6).

## Build report (stage 7)

```
## Built
What was built, and how to run it

## Changes from the scheme
What differs, and why

## Invariants
Blockers V3, V9 and defaults V1, V2, V4–V8 → passed / failed / not verified / not applicable
For each: the basis (scheme / script run / game shot / player) and the result
Deliberate departures: which default (never V1) → where → reason

## Self-check
Only violations and open risks, by rule number

## Assumptions
Including every decision made without the user's approval: context sheet, scheme

## Playtest tasks
Question → what to watch → what would change the design
```

## Review

```
## Summary
Up to three fixes that matter most, most important first. Broken blockers come before everything else.
If nothing is confirmed, say so.

## Invariants
Blockers V3, V9 and defaults V1, V2, V4–V8 → passed / failed / not verified / not applicable, each with its basis

## Violated
What is wrong, in words (rule) → where → effect on the player → how to fix → how to check the fix

## Not verified
Rule → missing data

## Satisfied: 1, 2, … | Not applicable: …

## Playtest tasks
```
