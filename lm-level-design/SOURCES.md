# Sources (for maintainers)

This file is for the human maintaining the skill. The agent does not need it, and SKILL.md does not reference it.

Rules marked "own" come from the author's practice, not from a specific source. Notes such as "iteration 1" or "author's review" name the test run or review during development that led to the rule.

## Rule → sources

### Core (references/rules-layout.md, references/rules-presentation.md)
- C1 → S1, S4, S5
- C2 → S1, S11, S20
- C3 → own (author's review, round 2), from the author's practice
- 1 → S2, S3, S13
- 2 → S6, S13, S22, S26
- 3 → S1, S10, S17, S19
- 4 → S2, S6, S10, S16, S22
- 5 → S6, S10, S13, S15
- 6 → S8, S10, S12, S13
- 7 → S1, S2, S4, S12, S16, S17, S23
- 8 → S14, S17, S18
- 9 → S1, S2, S5, S16, S19
- 10 → S1, S5, S10, S11, S16, S23
- 11 → S1, S8, S10
- 12 → S9, S13, S20, own (iteration 1: no occluded interactive objects)
- 13 → own (iteration 1), from the author's practice; "Safe finish" and "In focus" → own (author's review)
- 14 → own (iteration 2)
- Build procedure (SKILL.md) and checks.md → own (iteration 2)
- Invariants V1–V7 and mechanical checks → own (iteration 1); V8 and the V5, V7 checks → own (iteration 2)
- 2 (walkable area belongs to a zone, readable boundary) → own (iteration 1)

### Top-down 2D
- T1 → TD4, TD5, own
- T2 → S27, own
- T3 → TD6, own
- T4 → TD1, TD9, TD2
- T5 → S12
- T6 → S16
- T7 → TD3, TD9, S14, S18
- T8 → TD3, TD10
- T9 → TD7, TD8

### Isometric 2.5D
- I1 → S27, IS3, own (iteration 1: placement before reveal; iteration 2: reveal only between camera and character)
- I2 → IS8, IS9, own
- I3 → IS7
- I4 → IS4, IS5
- I5 → S21, IS6
- I6 → IS1, IS3, S25
- I7 → IS2
- I8 → own (author's review, round 2), from the author's practice; follows from I1

### Composition and object placement (v2)
- CP1 → CM3, CM7, CM16, CM21, CM22, own (iteration 1: clear paths, obstacle exception)
- CP2 → CM2, CM4, CM20
- CP3 → CM1, CM13
- CP4 → CM1, CM3, CM7, CM9, CM19, CM20, CM23
- CP5 → CM1, CM10, CM11, CM15, CM16, own (iteration 1: rest area needs a boundary)
- CP6 → CM12, CM13, CM14, CM22
- CP7 → CM2, CM14, CM18, CM24, CM25, own (iteration 1: order per layer)
- CP8 → CM6, CM8, CM17, CM26, CM27
- CP9 → CM1, CM8, CM28, CM29
- CP10 → CM1, CM6, CM7, CM17
- CP11 → CM2, CM3, CM10
- CP12 → CM2, CM19, CM27
- CP13 → CM2, CM10, CM19, O16
- CP14 → CM2, CM4 (CM4 disputes leading lines)
- CP15 → CM12, CM13, CM31, CM32, CM33, own (iteration 1: access, role and surface)
- CP16 → CM34, CM35, CM36, CM37, CM38, CM39, CM26
- CP17 → own (iteration 1; rewritten in iteration 2: terrain first, band not line, never plug); the forest-edge structure follows CM37, CM38
- CP8 (density), CP16 (no natural fence) → own (iteration 2)
- Notes by projection → CM1 (side view), CM6–CM9 and CM28 (top-down), CM4 (3D)
- Tests → CM11, CM16, CM21, S13

## Core and projection sources

- S1 Dan Taylor, "Ten Principles for Good Level Design", GDC 2013 — https://gdcvault.com/play/1017803/Ten-Principles-for-Good-Level
- S2 Christopher Totten, "An Architectural Approach to Level Design" — https://www.routledge.com/An-Architectural-Approach-to-Level-Design/Totten/p/book/9780815361367
- S3 The Level Design Book, Metrics — https://book.leveldesignbook.com/process/blockout/metrics
- S4 The Level Design Book, Flow — https://book.leveldesignbook.com/process/layout/flow
- S5 The Level Design Book, Pacing — https://book.leveldesignbook.com/process/preproduction/pacing
- S6 The Level Design Book, Wayfinding — https://book.leveldesignbook.com/process/blockout/wayfinding
- S7 The Level Design Book, Combat — https://book.leveldesignbook.com/process/combat
- S8 Smith & Worch, "What Happened Here?", GDC 2010 — https://www.gdcvault.com/play/1012647
- S9 Itay Keren, "Scroll Back" — https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers
- S10 Unity, "Level design basics" — https://unity.com/blog/level-design-basics
- S11 Mark Brown on Super Mario 3D World — https://kotaku.com/what-made-super-mario-3d-world-so-great-1691916400
- S12 Gregory Campbell, "Loopy design" — https://gamedeveloper.com/design/loopy-design-encourages-longer-play-sessions
- S13 Brendon Chung, "Level Design: Readability" — https://blendogames.com/news/post/2026-06-xx-leveldesign_readability/
- S14 Boris the Brave, "Lock and Key Dungeons" — https://www.boristhebrave.com/2021/02/27/lock-and-key-dungeons
- S15 Yellow paint debate — https://en.wikipedia.org/wiki/Yellow_paint_debate
- S16 cxong, "Level Design Patterns in 2D Games" — https://cxong.github.io/2019/10/level-design-patterns-in-2d-games
- S17 "Lessons From Celeste's Level Design" — https://primedpixel.github.io/posts/lessons-ive-learnt-from-celestes-level-design/
- S18 Mike Stout, "Level Design in The Legend of Zelda" — https://gamedeveloper.com/design/learning-from-the-masters-level-design-in-i-the-legend-of-zelda-i-
- S19 Jesse Schell, "The Art of Game Design" — https://research.tedneward.com/reading/gamedev/art-of-game-design/index.html
- S20 EOLT, "Level design" — https://eolt.org/articles/level-design/
- S21 Kotaku, Hades level design — https://kotaku.com/hades-level-design-is-less-random-than-it-seems-1845254545
- S22 Craig Stevenson, "Navigation and Wayfinding in a Dark Game" — https://www.gamedeveloper.com/design/navigation-and-wayfinding-in-a-quot-dark-game-quot-part-1
- S23 Josh Bycer, "Training Day in the Souls Series" — https://www.gamedeveloper.com/design/training-day-in-the-souls-series
- S24 "Pushing Push Forward Combat" — https://www.gamedeveloper.com/game-platforms/pushing-push-forward-combat-with-gameplay
- S25 80.lv, "How Isometric Environments Are Made" — https://80.lv/articles/how-isometric-environments-are-made/
- S26 Kevin Lynch, "The Image of the City" (1960), via S6
- S27 The Dragon Loft, "An Experiment in Dealing with Occlusion" — https://thedragonloft.blogspot.com/2014/04/an-experiment-in-dealing-with-occlusion.html

## Other sources cited by the kept rules

- O16 "Framing and Centering" — https://gamedeveloper.com/design/framing-and-centering-directing-player-attention-in-open-3d-worlds

## Top-down 2D sources

- TD1 Boris the Brave, "Dungeon Generation in Enter the Gungeon" — https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon
- TD2 Kudzu, "Zen and the art of retro level design" — https://gamedeveloper.com/design/zen-and-the-art-of-retro-level-design-in-kudzu-
- TD3 Mark Brown, Boss Keys: A Link to the Past dungeons (transcript) — https://amara.org/subtitles/eYhYYN1TyE9U/en-gb/1/download/The%20Legend%20of%20Zelda%20A%20Link%20to%20the%20Pasts%20dungeon%20design%20%20Boss%20Keys.en-gb.srt
- TD4 ChipWits, "3/4 Perspective?" — https://chipwits.com/2023/03/04/game-design-blog-3-quarter-perspective/
- TD5 Raymond Schlitter, "Pixelblog 4: Graphical Projection Part 2" — https://slynyrd.com/blog/2018/4/12/pixelblog-4-graphical-projection-part-2
- TD6 Critpoints, "Hotline Miami Review" (level analysis) — https://critpoints.net/2016/04/23/hotline-miami-review/
- TD7 GB Studio Central, "Oracle of Seasons and Expanding Corridors" — https://gbstudiocentral.com/?p=2074
- TD8 "How Hyper Light Drifter balances difficulty with fairness" — https://gamedeveloper.com/design/how-i-hyper-light-drifter-i-balances-difficulty-with-fairness
- TD9 Cortes Studio, "Hyper Light Drifter guidance design" — https://medium.com/cortes-studio/hyper-light-drifter-guidance-design-review-and-analysis-5fb69f8ed786
- TD10 Zelda Dungeon, "Brilliance in Level Design: Eagle's Tower" — https://www.zeldadungeon.net/?p=11020
- TD11 PokéCommunity, "The makings of a good route" — https://www.pokecommunity.com/threads/the-makings-of-a-good-route.528838
- TD12 Unity, "2D game perspectives reference" — https://docs.unity.com/en-us/engine/6000.3/manual/unity2d/2d-game-development/2d-game-perspective-reference

## Isometric 2.5D sources

- IS1 Unity Blog, "Smoke, mirrors and scrolling textures: behind the scenes of TUNIC" — https://blog.unity.com/games/smoke-mirrors-and-scrolling-textures-behind-the-scenes-of-tunic
- IS2 "Into the Breach dev on UI design: sacrifice cool ideas for clarity" — https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-
- IS3 Blizzard, Diablo IV Quarterly Update March 2022 (world and dungeon art) — https://news.blizzard.com/en-us/article/23788294/diablo-iv-quarterly-updatemarch-2022
- IS4 PC Gamer, "Why does isometric perspective suit Disco Elysium?" — https://www.pcgamer.com/games/rpg/why-does-isometric-perspective-suit-disco-elysium-you-can-design-the-entire-game-as-if-it-was-a-painting
- IS5 Obsidian, Pillars II Update #30 "From blockout to completion" — https://eternity.obsidian.net/eternity/news/pillars-of-eternity-ii-deadfire-update-30---from-blockout-to-completion-the-environments-of-pillars-ii
- IS6 Boris the Brave, "Dungeon Generation in Diablo 1" — https://boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1
- IS7 Path of Exile dev tracker, WASD movement in isometric environments — https://v2.devtrackers.gg/pathofexile/p/89fd76f9-wasd-movement-in-isometric-environment-concern
- IS8 itch.io, "Isometric ramps design advice" — https://itch.io/t/1207184/isometric-ramps-design-advice
- IS9 GameDev.net, "Is isometric view too confusing for modern gamers?" — https://code3d.gamedev.net/forums/topic/698455-developing-new-game-is-isometric-view-too-confusing-for-modern-gamers
- IS10 GDC 2023, "How the TUNIC developers built a mysterious world" — https://www.gamedeveloper.com/gdc2023/video-how-the-tunic-developers-built-a-mysterious-world
- Also used: S21 (Hades), S25 (80.lv isometric environments), S27 (Dragon Loft occlusion)

## Composition and placement sources

- CM1 Frozenbyte wiki, "Level Art: Composition" — https://wiki.frozenbyte.com/index.php/Level_Art:_Composition
- CM2 Mateusz Piaskiewicz, "Composition in Level Design" — https://gamedeveloper.com/design/composition-in-level-design
- CM3 The Level Design Book, Environment art — https://book.leveldesignbook.com/process/env-art
- CM4 The Level Design Book, Composition (massing) — https://book.leveldesignbook.com/process/blockout/massing/composition
- CM5 The Level Design Book, Cover — https://book.leveldesignbook.com/process/combat/cover
- CM6 rpgmaker.net, "Map making, a set of guidelines (forest)" — https://www.rpgmaker.net/tutorials/597
- CM7 rpgmaker.net, "The Do's and Don'ts of Mapping, Part 1" — https://www.rpgmaker.net/articles/502
- CM8 RPG Maker Web, "Mapping Forests" — https://www.rpgmakerweb.com/blog/mapping-forests
- CM9 PokéCommunity Daily, "Make maps stand out" — https://daily.pokecommunity.com/2016/12/04/make-maps-stand
- CM10 ArtWod, "Environment art mistakes and how to fix them" — https://artwod.com/blog/environment-art-mistakes-artists-make-and-how-to-fix-them
- CM11 Blendo Games, "Skin Deep: Art Density" — https://blendogames.com/news/post/2025-07-02-skindeep_art/
- CM12 80.lv, "3D environment artist on what makes environments believable" — https://80.lv/articles/3d-environment-artist-on-what-makes-environments-believable/
- CM13 Xbox Wire, "Starfield, clutter, and the story behind Bethesda's love of junk" — https://news.xbox.com/en-us/2023/12/13/starfield-clutter-and-the-story-behind-bethesdas-love-of-junk/
- CM14 Jobye Karmaker, "My guiding art principles" (Far Cry 4, Splinter Cell) — https://www.gamedeveloper.com/design/my-guiding-art-principles-retrospective-on-work-from-far-cry-4-splinter-cell-blacklist
- CM15 80.lv, "Environment design: modularity, color, composition" — https://80.lv/articles/environment-design-modularity-color-composition/
- CM16 80.lv, "Professional advice: improving your environment" — https://80.lv/articles/professional-advice-improving-your-environment/
- CM17 80.lv, "Tips on creating a perfect forest" — https://80.lv/articles/tips-on-creating-a-perfect-forest/
- CM18 Dan Cox, GDC 2014, "What Modern Interior Design Teaches Us About Environment Art" (notes) — https://sites.google.com/a/c.ringling.edu/ringling-ca-ga-wiki/gdc-notes/gdc-2014_1
- CM19 Fiveable, "Principles of set dressing" — https://library.fiveable.me/production-design/unit-10/principles-set-dressing/study-guide/LSIjIcsSt7EFFNgR
- CM20 "Game design and Gestalt laws" — https://gamedev.net/blogs/entry/2263607-game-design-and-gestalt-laws
- CM21 PulseGeek, "Place narrative props without blocking gameplay" (low-authority; numbers not used) — https://pulsegeek.com/articles/place-narrative-props-without-blocking-gameplay/
- CM22 80.lv, "5 rules of environment design" — https://80.lv/articles/5-rules-of-environment-design
- CM23 DesignFiles, "15 interior design rules" (rule of three, focal point) — https://blog.designfiles.co/interior-design-rules/
- CM24 Garden Design, Japanese garden principles (asymmetry, ma, miegakure) — https://www.gardendesign.com/landscape-design/japanese-garden.html
- CM25 HGTV, "The rule of three in gardening" — https://www.hgtv.com/gardening/garden-design/what-is-the-rule-of-three-in-gardening
- CM26 StraySpark, "Building believable biomes with procedural scatter" (low-authority; numbers treated as defaults) — https://www.strayspark.studio/blog/building-believable-biomes-procedural-scatter
- CM27 University of Florida IFAS, landscape design: plant composition (EP449) — https://ask.ifas.ufl.edu/publication/EP449
- CM28 Slynyrd, "Pixelblog 21: Top Down Objects" — https://www.slynyrd.com/blog/2019/9/18/pixelblog-21-top-down-objects
- CM29 Slynyrd, "Pixelblog 44: Top Down Trees" — https://slynyrd.com/blog/2023/5/22/pixelblog-44-top-down-trees
- CM30 80.lv, "The art of the background: shapes and lines" — https://80.lv/articles/the-art-of-the-background-shapes-and-lines

- CM31 Smokey Bear, "Campfire safety" (clearances) — https://smokeybear.com/campfire-safety
- CM32 Mapcore, "How do you furnish your levels?" ("why would this thing be here") — https://www.mapcore.org/topic/14761-how-do-you-furnish-your-levels-techniques-philosophy/
- CM33 Game Developer, "Function: the key to good game art direction" — https://gamedeveloper.com/art/function-the-key-to-good-game-art-direction
- CM34 "Landscape painting rules" (avoid duplicated forms, even groups, equal spacing) — https://community.sketchucation.com/uploads/imported_attachments/UCKX_LANDSCAPERULES.pdf
- CM35 Streamline Publishing, "Perfect is overrated" (asymmetry over mirror arrangement) — https://streamlinepublishing.com/inside-art/perfect-is-overrated/
- CM36 Natural Navigator, "What are trampling-tolerant plants?" (zones across a path) — https://www.naturalnavigator.com/news/2023/05/what-are-trampling-tolerant-plants/
- CM37 Wikipedia, "Forest edge" (gradual transition, indistinct outline) — https://en.wikipedia.org/wiki/Forest_edge
- CM38 natur&ëmwelt / GFN, "Junction between forest and farmland" (edge zones) — https://www.gfn.lu/lebensraum-waldrand/?lang=en
- CM39 Spatial patterns in a temperate forest (clumped seedlings, spaced adults) — https://pmc.ncbi.nlm.nih.gov/articles/PMC8282035
- CM40 80.lv, "Approaching organic environment building" — https://80.lv/articles/approaching-organic-environment-building

## Known contested points

- Leading lines: CM2 and others recommend them; CM4 calls them an artifact of drawing over screenshots. Kept as support only (CP14).
- Shape and colour psychology (angular = danger): CM3 advises not to rely on it. Removed from composition.md.
- Detail ratio (70/30, 80/20): sources give different numbers and call it a feel. Stated as "about a third", not a measurement (CP5).
- Odd counts: comes from garden and interior design, not from game sources. CP4 no longer gives a count (author's review, round 2). CP7 only says that odd counts fit the natural layer.
- Clustering: tile-map guides warn against clumps of identical objects, environment art sources recommend clusters. Resolved as mixed-size groups plus a limit on identical neighbours (CP4, CP9).
- Campfire distances (CP15): real-world fire safety values (about 3 m bare circle, 15 ft from flammables) scaled down to game defaults of about 1.5 m and 4–5 m; adjust to the project's scale.
- "Fill all empty ground with detail" (CM6) contradicts rest areas (CM1, CM10, CM11). Rest areas win (CP5).

- Yellow paint: default is subtle and medium guidance, with explicit guidance only when justified (core rule 5).
- Dead ends: allowed only with a function (core rule 7).
- Climax: sources allow the strongest beat before the end. The author's default since 2026-12-01: the climax is the last significant beat, and an earlier one is named as deliberate (core rule 9).
- Metric margin: no fixed percentage, taken from the project (core rule 1).
