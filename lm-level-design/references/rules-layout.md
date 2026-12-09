# Context and layout rules

Read this file before drawing the scheme of a whole location (stages 1–2 of `procedure.md`) and when reviewing the structure of a location: zones, goals, paths, gating, pacing.

Contents:
- Context: C1 Mood and meaning, C2 Key idea, C3 Content rules
- 1 Metrics and scale
- 2 Zones and sub-zones
- 14 Area budget
- 3 Goal
- 4 Landmarks and preview
- 5 Guidance along the critical path
- 7 Loops, side paths, returns
- 8 Gating
- 9 Rhythm and pacing
- 10 Teaching

Rules 6, 11, 12 and 13 are in `rules-presentation.md`. Rule numbers are stable: other files refer to them as "core rule N".

---

## Context

### C1. Mood and meaning of the location

**Rule.** Define the mood and meaning of the location. Sources, in priority order:
1. **Story**: what happens to the hero here and what the player should feel.
2. **Type and function of the place**: who lives here and why the place exists.
3. **Genre**: gives the default mood.

When sources conflict, the higher-priority source wins. If there is a story, list the location's story events: goals, encounters, discoveries, twists. They feed rules 3, 8, 9 and 11.

If the brief states the mood, take it as given. Otherwise derive it from the sources above. In both cases write the mood and its source into the plan in one or two lines, so that the user sees it and can correct it before the layout is fixed.

**Why:** mood determines pacing, lighting, how wide spaces are and how strong the guidance is.

**Check.**
- The location's mood is named, together with its source: story, place or genre.
- If there is a story, the location's story events are listed.

### C2. Key idea (if any)

**Rule.** If the location has its own mechanical idea (a new mechanic or a special situation), state it in one sentence and build the zones around it. If it has none, the location relies on the game's core mechanics, and no separate idea is needed.

**Why:** a single idea makes the location coherent.

**Check.**
- If there is an idea, every major zone uses or develops it. Rest zones are the exception.

### C3. Content rules

**Rule.** Content rules are a project's own decisions on where each kind of interaction goes: a reward, a key, a rest point, a story scene, an enemy group. Where the project or the user has made them, read them and follow them: the locations of one game follow the same rules. A location departs from one only if the plan names the departure and its reason.

Do not write content rules yourself. Where the project has none, the staging principles in `SKILL.md` are the defaults, and a decision they do not give (how often a rest point comes, how far a key lies from its lock) goes into the plan as an assumption.

**Why:** a rule the builder writes for itself turns into gameplay props that the place does not explain, such as a pile of crates in the middle of a hall "for cover".

**Check.**
- Every place with an interaction follows the staging principles and the project's content rules, or the departure is named with a reason.
- No cue has two meanings (rule 6).

---

## Rules

### 1. Metrics and scale

**Rule.** Derive all geometry sizes from player metrics and construction metrics. Judge scale by how it feels in the game, not by real-world architecture. Size zones against the camera frame as well: by default the player sees one room or one encounter at a time, not several at once. If the project has no metrics, suggest building a metrics test map before level work begins.

**Why:** geometry that ignores metrics produces impassable spots or empty, stretched-out spaces.

**Check.**
- Metrics are known. If not, ask, or adopt assumptions and list them at the start of the answer.
- Mandatory traversal on the critical path does not demand the exact maximum of a metric. Take the margin from the project, or state it as an assumption.
- Passability is judged for the worst case: combat, rushing.
- No geometry leaves the player unable to tell whether the character fits through.
- Every narrow spot is deliberate and named.
- The size of each zone and each encounter is compared with the camera frame. One screen does not show several encounters at once, unless that is deliberate.

### 2. Zones and sub-zones

**Rule.** Divide the location into zones, and large zones into sub-zones.
- Neighbouring zones differ in at least two of: palette, lighting, spatial form, landmark, material, sound.
- A sub-zone keeps the shared traits of its zone (material, palette, architecture) and differs by a set of objects that expresses its function: market, residential block, barracks.
- Every exit from a zone has a purpose. There are no superfluous exits.
- All walkable area belongs to a zone with a purpose. The location and each zone have a readable boundary (CP17). The area of each zone follows rule 14.

**Why:** small, distinguishable parts are easier to remember, and the player builds a mental map from them. Open space without a boundary or a purpose leaves the player with no idea where to go.

**Check.**
- No walkable area is left outside the zones, and the boundary of the walkable space reads without walking into it.
- Neighbouring zones differ in at least two features.
- Sub-zones of one zone read as parts of it, and each has its own function and object set.
- From any frame it is clear which zone and sub-zone the character is in.
- Zone boundaries are noticeable: passage, gate, change of material, change of height.
- Every exit leads to the critical path, a side path or a loop.

### 14. Area budget

**Rule.** Area follows use. Draw the map around the walkable space, and do not leave large dead pieces in it.
- **Masses are welcome.** A mass the player cannot enter (a forest, rocks, water, a block of buildings) is a normal tool. It frames a path, closes an edge of the map, surrounds a reward or a clearing, hides what comes next, forms a backdrop. Give every mass its job.
- **Dead area.** The player sees only the edge of a mass: as deep as the camera shows from the nearest walkable point. What lies deeper is dead area: nobody enters it and nobody sees it.
- **Keep dead area small.** A little dead area is harmless, for example in the corners of the map. A large solid piece is an error. Default: every single piece of dead area is smaller than one screen, unless it has a stated reason.
- **Fix a large dead piece** by making the mass thinner, by cutting clearings, paths or a point of interest into it, or by turning it into a zone the player can enter.
- If the brief makes such a place important, make it a zone: give it paths, clearings and a reason to enter.
- In the scheme, state the area of every zone and of every large mass. The more the player does in a zone, the more area it gets.

**Why:** a large area the player neither enters nor sees costs work, gives nothing, and squeezes the walkable space into what is left.

**Check.**
- The scheme lists the area of every zone and the job of every mass.
- Every single piece of dead area is smaller than one screen, or has a stated reason.
- No place that the brief treats as important is a mass the player cannot enter.

### 3. Goal

**Rule.** Set a goal for the location and for each zone. If there is a story, take goals from its events (C1). The goal reads from the space itself. Show *what* to do and leave the choice of *how*. Rewards for goals follow rule 13.

**Why:** a player who knows what to do moves with confidence, and freedom of method makes the solution feel like their own.

**Check.**
- The goal of the location and of each zone can be phrased as the player's action and its target.
- From the entrance of each zone, its goal or the direction to it is visible.
- The starting position faces the main direction.
- The goal is the main compositional focus of the frame (CP2 in `composition.md`).
- Key tasks have more than one solution, or the single solution is a deliberate choice.

### 4. Landmarks and preview

**Rule.** Place large landmarks that the player sees from most of the location or meets again and again. Show goals, key rewards and upcoming zones before they become reachable. Techniques:
- a view of upcoming zones from the entrance;
- a reward that is visible but not yet reachable;
- "show, hide, show closer";
- a panorama on entering a new zone.

**Limited frame.** In top-down and isometric views the camera shows about one screen, and nothing is seen from afar. There:
- a landmark is a large feature that crosses several screens or that the routes pass repeatedly: a river, a main road, a cliff line, a tower, a square. The player meets it from several sides and knows where they are;
- each zone has a local landmark on the screen of its main junction;
- a preview works at screen distance: the goal or reward stands on the same screen as the path, behind a barrier that reads clearly (water, a drop, a fence, a locked gate). A camera move, a wider room and a story cue are the other tools;
- a panorama is the entry screen of a zone, composed to show the zone's dominant (CP2).

**Why:** a goal the player has already seen gives direction and builds anticipation.

**Check.**
- The location has at least one landmark that is visible from most of its space or, with a limited frame, met repeatedly along its routes. Landmarks differ in scale and silhouette.
- With a limited frame, every zone has a local landmark at its main junction.
- The location goal is visible or previewed from at least one point in the first half of the critical path.
- If the goal is hidden for a long stretch, there is a point where it is shown again, and closer.
- If the goal is visible but the direct way to it is blocked, the reason reads clearly: cliff, water, gate.

### 5. Guidance along the critical path

**Rule.** Make the critical path stand out with means that draw attention. Choose strength from this ladder:
- **subtle:** architecture, lighting, composition, leading lines;
- **medium:** markers (narrative or plain high-contrast objects), breadcrumbs, movement, sound;
- **explicit:** painted path (for example "yellow paint"), UI, hard barriers.

By default use subtle and medium means. Use explicit means only where the path is not clear from the geometry, or if the user reports that players get lost. If explicit marking can be switched off, the level must be completable without it.

Markers with the same purpose follow one principle: same function, same kind of placement, a shared light or colour accent. Their form may change between zones to match the setting, for example lanterns in the city and torches outside it. Within a zone, markers with the same purpose look the same.

**Why:** too little guidance leaves players stuck, and too much explicit guidance breaks immersion.

**Check.**
- At every fork, the critical path differs from side paths by at least one means.
- In a chain of markers, the next marker or the goal is visible from each one. A landmark or a single hint does not need this.
- Markers in different zones are recognisable as one type through the shared principle.
- Important things sit in the player's direction of movement.
- Leading lines are used where there is a choice of direction.
- Every explicit means has a stated reason.

### 7. Loops, side paths, returns

**Rule.** Prefer loops to dead ends.

Every side path ends in a reward or connects to another route. Reward types:
- item or resource;
- secret;
- lore;
- view;
- shortcut;
- optional challenge.

Side path types:
- **free**;
- **conditional**: opened by an item, ability or story event;
- **risky**: a short, hard route that rewards skill.

When a mandatory return goes through the same space, use one of:
- a loop;
- a shortcut unlocked from the far side, the side the player reaches later;
- a changed state of the space: lighting, time of day, enemies, destruction;
- travel without player input: teleport, cutscene, transport.

**Why:** a pointless dead end stops exploration, while a loop or a changed space turns a return into progress.

**Genre exception.** In metroidvanias, souls-likes and looping dungeons, returning is part of the design. There, check that every return gives something new. Shortcuts to the hub or rest point open early.

**Check.**
- Every dead end has a function and is visually marked. The function is one of: reward, world boundary, ambush, story moment.
- A reward's value is proportionate to the length and difficulty of the side path.
- Side paths look different from the critical path.
- No stretch of the critical path is traversed twice unchanged.
- If the location exit is near the entrance, there is a short way back to it once the goal is reached.

### 8. Gating

**Rule.** Progress is opened by locks and keys.

If there is a story, use story locks first:
- an event;
- a conversation;
- a quest;
- a character's permission;
- a change in the world after a story moment.

Introduce an item key only when the story gives no lock, and justify it through the world.

A lock is either:
- **hard**: impassable without the key;
- **soft**: for example a strong enemy that can be avoided.

For a non-linear location, sketch a dependency graph (what opens what) separately from the map.

**Lost progress.** Some state can be lost: a key is consumed, a door closes behind the player, a block is pushed into a corner, a drop is one-way. For every branch where the player spends or loses something, check what comes after. From every state the player can reach, the location can still be completed, or the state leads to a reset the game provides: a checkpoint, a reset switch, a key that comes back.

**Why:** a story lock needs no extra justification and strengthens the story, and the graph shows whether the player has any real choice. A lock that can be opened in the wrong order and leaves the player stuck is the worst error a level can have.

**Check.**
- Every lock is justified by the world or the story.
- Every lock is visible and understandable before the key is found.
- A mandatory key cannot be missed: it lies on the critical path or is protected by a barrier.
- Impossible routes look impossible.
- No state the player can reach leaves the location impossible to complete, unless it leads to a reset the game provides (V9).

### 9. Rhythm and pacing

**Rule.** Build the location from beats and alternate tension with rest. Tie beats to space: each beat happens in a specific zone or sub-zone, and a change of beat coincides with a change of space where possible. If there is a story, its events are the anchor beats.

Rhythm runs on two axes:
- **gameplay pace:** combat, challenge, exploration, rest;
- **visual rhythm:** open/closed, light/dark, wide/narrow, high/low.

For each significant beat, state in one line what the player decides or does, what tells them so, and what a mistake costs.

Repetition is allowed as a motif with variation. By default, a location starts calm and changes pace before the climax. The start itself is a safe space: nothing threatens the player before they have looked around. A whole location has at least one syncopation (a beat that breaks the expected rhythm) and one memorable set piece. A single room or zone does not need its own.

**One place, one job.** A place holds one encounter (a fight or a test) and what belongs to it: its checkpoint, its reward, the mechanism it guards. Two encounters do not share a screen, and events are not stacked in one spot. Inside a place, things follow the player's approach, as the staging principles in `SKILL.md` say: rest in safety, then the guards, then what they guard.

By default, the last significant beat of a location is its climax: the largest encounter, built on the mechanics the location has taught. The location may end right there, or with a short resolution: the reward and the exit. Nothing new comes after the climax: no new mechanic, test or lock. A climax that comes earlier is a deliberate decision and is named.

**Why:** constant tension dulls perception, contrast makes peaks felt, and a change of space reinforces a change of pace.

**Check.**
- There is a beat list tied to zones and sub-zones, and peaks alternate with lulls.
- Every significant beat names the player's decision, its cue and the cost of a mistake.
- Each change of pace coincides with a change of space, or the reason it does not is stated.
- The start is a safe space, or a start under threat is named as deliberate.
- No screen holds two encounters, and no spot collects several events at once, or the case is named as deliberate. On the scheme, the script reports each case.
- In each encounter the player reaches the guards before what they guard, and no rest or respawn point lies where the fight will come.
- After every peak of tension there is a safe zone with no threats.
- Neighbouring zones do not match on both activity type and space type at once, unless it is a deliberate motif.
- Every repetition of an element (room type, enemy, obstacle) changes at least one parameter: composition, geometry, difficulty, combination.
- Overall intensity rises to the climax. The climax is the last significant beat and uses the mechanics the location taught, or an earlier climax is named as deliberate.
- Nothing new is introduced after the climax. A resolution, if there is one, takes a small share of the area and of the time. The level does not end under attack (rule 13).
- A whole location has at least one memorable set piece and one syncopation. This check does not apply to a single room or zone.

### 10. Teaching

**Rule.** Introduce each new mechanic, enemy or hazard in four steps:
1. **show** it in a safe situation;
2. **raise the stakes**: remove the safety net;
3. **develop**: extend the task;
4. **twist**: add a new element on top of the learned one.

The steps may be spread over several rooms or locations. If the element was already learned in earlier levels, start at step 3. Show an important hazard before it starts to punish.

**Why:** players learn by doing, without text, and each variation brings something new with the same mechanic.

**Check.**
- On the first encounter with a new element, a mistake does not cause death or a large loss of progress.
- There is at least one intermediate situation between introduction and test.
- Two new elements are never introduced at the same time.
- The final test checks understanding of the mechanic, not just an enemy with more health.
- Understanding the mechanic does not require tutorial text, unless the user says otherwise.
