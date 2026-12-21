---
name: voidfx-edit
description: The user's preferred editing style for short vertical fan edits ("voidfx" style). The current Dexter STANDARD is "The Perfect Girl" v11 (edits/perfect_girl, approved as adequate); the speedster standard is edits/remedy (Flash x Remedy v7, approved as adequate; previous: edits/still_friends). New edits start from a standard with edit/tools/new_edit.py. Use for ANY request to make, remake, recut or restyle an edit, TikTok/Reels/Shorts edit, fan edit, scene-pack edit or music edit, even if the style isn't named. Covers the style rules (beat-grid timing, themed transitions, grade, framing, loop ending, SFX level), the build workflow with the tools in edit/, and the QA checklist.
---

# voidfx edit style (the user's default)

Every edit made in this repo uses this style unless the user asks otherwise. It was first
reverse-engineered from the reference `doomsday_voidfx_9x16` (analysis: `docs/style-breakdown.md`;
first build: `edit/config.py`).

## The Dexter standard (user-approved, 2026-11-14): `edits/perfect_girl`

**Dexter × "The Perfect Girl" (Mareux) v11 is the Dexter standard.** The user's words: "This edit is adequate, make it a standard."
Like the Flash standard, **adequate means the floor, not the target**: every new Dexter edit should beat it and say how.
`python edit/tools/new_edit.py <name> --song ... --section ...` defaults to it (`--from perfect_girl`; it carries MBLUR, BUMP and LETTERBOX).
What it adds to the rules below (each was learned the hard way over 11 versions; see the preference log):
- **Few, crafted, physical Dexter set-pieces beat many effects.** The approved pieces: `trophy` (scalpel nick -> bead of blood holding the next shot -> dive -> glass slide press, no label), `codepage` (Harry's Code on a turning notebook page), `tear`, `panes`, `carve` (carving knife glide, slash, split), `shades` loop. Rejected along the way: generic mood graphics (outrun sun, neon trace, streetlights, rain/wiper, rack focus, light trails, split-flap), opening-credits rituals (tee, sink drain), repeated blood spatter, anatomical/abstract pieces (iris, latex glove), and any on-screen text (case labels, subtitles, narration).
- **Every graphic must do the transition's work** (hold or reveal the next shot), and **the focal beat must be emphasised**: big, readable, slow-motion build into a hard hit (flash + jolt).
- **Pacing for a slow song:** 12 slots on the song's real beat (0.465 s at 129 BPM half-time), one 5-beat hold, cuts within one frame of the beat.
- **Cinematic layer:** letterbox bars over the opening bar that open on the drop and close again before the loop seam; a red Dark Passenger outline on one dark shot; neon-noir grade.
- **Check what the user means by a time:** list the transition windows and say which one covers it before changing anything (the "8 seconds" mix-up cost two rounds).

## The previous Dexter standard (user-approved, 2026-11-12): `edits/x_gon`

**Dexter × "X Gon' Give It To Ya" v3 is the standard for Dexter edits** ("I like this edit, make it a standard").
Start new Dexter edits from it (`python edit/tools/new_edit.py <name> --song ... --section ...`, `--from x_gon` is the default).
It keeps every New Person rule below (moving shots, auto framing, drawn physical transitions, previews, QA) and adds:
- **A new kit for every song.** Never reuse the previous edit's transitions (the user rejected X Gon' v1 for that). Design drawn, physical, labelled objects from the song's own words, sound and mood (Kit IV is the model; see its table and the song-tailoring method). Whips, cuts and punch-ins are glue only.
- **Act out the song:** pick the section the listener knows (the hook), transcribe the vocal stem for word times, and land each key word's transition on the nearest half-beat; when the hook repeats, mirror the plan with a different object for the same word.
- **Sparse lyric hits** (`TEXT`): a few key words, impact/type/pop, white with red keywords, fading out; only on punch-in shots.
- **Polish defaults:** `MBLUR = True` (motion blur inside every transition), soft zoom bumps on the strongest kicks only (`BUMP = 0.028`, `BUMP_KICKS`, `BUMP_DECAY = 0.12`), no snare colour-split hits, a gritty grade (con 1.2, sat ×0.85, reds kept).
- **The loop is a thematic object that reads instantly** (the vinyl record: fast pull-back plus a tilted turntable view). If a loop object isn't recognisable in its first few frames, fix it.
- **Rhythm:** 18 slots of 2 and 4 half-beats on even half-beats (first cut at 4, last slot 3 plus the tail), punch-ins on the lyric's key words.

## The previous Dexter standard (user-approved, 2026-11-12): `edits/new_person`

**Dexter × "New Person, Same Old Mistakes" v6 is the standard for Dexter (and grounded-character) edits.**
The user liked the edit and all its transitions. Start new Dexter edits from it:
```bash
python edit/tools/new_edit.py <name> --song media/<song>.mp3 --section media/<name>_section.json
```
(`--from new_person` is the default.) What makes it the standard; each point is a rule:
- **Every shot moves.** Pick shots with `python edit/tools/motion.py <packs> --scores media/dexter_scores.json`, using motion ≥ 0.6. The QA "still steps" count (frame-to-frame change < 0.3) must be 0. No shot may read as a still picture.
- **Faces are framed on point:** `frame='auto'` on every shot (crop sized so the face is about 30% of the height, eyes in the upper third, tracking both axes).
- **Every transition is a custom drawn graphic, physical and labelled:** `badge` (opener), `tape`, `newspaper`, `bag`, `blinds`, `plastic`, `crown`, `red`, `knife`, `casefile`, plus the `slidebox` loop. Plain whips and cuts are glue only (2 whips and 4 cuts in 16 shots).
- **Overlays are sparse:** `idbox` face-lock on 3 shots, all white text. No stamps or evidence markers (the user rejected them here).
- **The loop is a thematic graphic** (`slidebox`: the edit becomes his slide collection), not just an effect.
- **Rhythm:** the section is a chorus of 6 bars (48 half-beats; 18.95 s at 76 BPM). Cuts fall on the kicks, which land on off-beats here, so slot lengths run 3-3-2 (first cut at half-beat 5).
- **Footage:** plain 720p extract (no AI upscaling, per the user). Grade sat 0.45–0.6, rk 1.0, con 1.12, tint (1.04, 1.0, 0.96), gain lifted on night shots.
- **Quality bar:** hard cuts within one frame of the beat; no black or frozen frames; still steps 0; seamless loop seam; every transition previewed with `render.py sheet`, and fixed if any edge, colour or text clips.
- **Every new edit gets its own transitions, made for its song** (user, 2026-11-12: X Gon' v1 "reuses too many of the same transitions"). Take the standard's structure, rhythm, framing and quality bar, but not its kit: build a fresh set of drawn, physical graphics from the song's own words and sound (transcribe the vocal stem, see Kit IV), and reuse at most one or two earlier transitions.

## Earlier Dexter standard (user-approved, 2026-11-10): `edits/hold_on`

**`edits/hold_on/config.py`, Dexter × "Hold On, We're Going Home" v3, was the first standard; `new_person` supersedes it.** The user
asked for it to be the template for future edits. Start every new edit from it, and match or
beat it on the quality bar below. Where an older rule in this file disagrees with the standard,
the standard wins.

**Starting a new edit**
```bash
python edit/tools/sections.py media/<song>.mp3 -o media/<name>_section.json
```
```bash
python edit/tools/new_edit.py <name> --song media/<song>.mp3 --section media/<name>_section.json
```
This writes `edits/<name>/config.py` with the standard's 22 slots: lengths, transitions,
overlays, punch-ins, grade and push. Each slot names the kind of shot it wants. Fill `src`,
`pack` and `x` for every slot (the config refuses to build while any slot is empty), then
retune grade and gain per shot.

**What the standard is**
- **Song section:** the last chorus with full drums, exactly 8 bars (64 half-beats; 19.2 s at 100 BPM). The video is exactly that long, so the closing drum fill loops onto the chorus downbeat.
- **Rhythm:** first cut at half-beat 4, then 2-4-2-4-2-3-3-2-4-2-2-4-2-2-4-2-2-2-4-2-5 half-beats. Every cut is on a beat (hard cuts measured at 0 ms).
- **Big hits:** the heaviest moments sit on the loudest measured hits: knife on the loudest early snare (#10), punch-in (#26), blood spatter (#38), punch-in on the poster (#46), red flash on the loudest kick (#52). With a new song, move cuts so these land on its loudest hits (`sections.py` lists them).
- **Transition order:** leaf → leaf → **knife** → blur → smoke → dip → **scope** (microscope dive into the held object) → blood pour → cut + punch → spin → whip → **polaroid** → drops → whip → **confetti** → cut → punch + vertical whip → cut → **red** → cut → **plastic** → **iris** loop.
- **Arc:** sunlit public persona → darker, effects build → lab/blood climax at about 7 s → celebration colliding with the dark (parade vs red-lit stares) → red light → cold blue → warm still hold → loop.
- **Shots:** 22 clips, mostly face close-ups. Sources are chosen by measured sharpness and face size (`tools/score.py`): the standard's median face sharpness is 261 and faces average 61% of frame height. No scene is repeated across packs, and each clip has a moment of change inside its slot.
- **Grade:** muted (sat 0.35–0.55, con 1.12, tint (1.04, 1.0, 0.96)), reds protected (rk 0.8–1.0), dark shots lifted with gain 1.3–1.45, plus bloom, vignette and grain. A push-in of 5–8% runs on every clip.
- **Sound:** the song section is untouched; synthesized SFX per transition sit about 23 dB under the music.

**Quality bar (check before delivering)**
- Hard cuts within one frame of the beat (`render.py` QA in the workflow); the loop seam is close to a normal frame step; the length equals the section exactly.
- No WARNING lines from `extract.py` (no frozen frames).
- Median face sharpness ≥ ~200 and mean face size ≥ ~55%.
- Every transition previewed with `render.py sheet` before the final.
- Avoid what the user rejected (glass light-streak glow, floating slides, water, glass shatter); see the preference log.

**Speedster / superpower standard (user-approved 2026-11-16): `edits/remedy`.**
The Flash × "Remedy" (RJ Pasin) v7 (the user's words: "This edit is adequate, make it a standard"). Start new
powered-character edits with `new_edit.py <name> --song ... --section ... --from remedy`, then fill the 16 slots,
list the new song's silent steps in `GAPS`, and build an all-new set of transitions for the new song. It is the
floor, not the target. What makes it the standard; each point is a rule:
- **A reference edit sets the look, not the shots:** the reference TikTok gave the vocabulary (slabs of light, collage
  panels, a title); the shots and transitions were new.
- **Every transition is used once** (glue included): 16 different transitions in 16 cuts (kits XIII-XVII).
- **Every hit is animated:** light slabs on every kick and snare (top/bottom bands, never the face line), the real
  chest emblem pulsing on the big hits, and the 808's silent steps given their own move (frame splits, chroma snap,
  colour drain). Bumps on the big kicks.
- **Anchored to the real footage:** the emblem trace finds, fits and traces the actual emblem (ring and bolt) with
  lightning; emblem pulses and the emblem-to-emblem burst use the real emblems.
- **A graphic into a transition:** THE FLASH title builds over the calm bar and the camera dives through its letters.
- **The loop is the biggest moment:** the cortex wall (curved, live screens) with a hero lightning strike that sets
  off a surge flipping every screen to the first shot, then a rush back in.
- **Smoothness pass before delivery:** measure frame-to-frame jumps and brightness spikes; exposure-match strobes, keep
  cut flashes small (~0.10), eased (smootherstep) camera moves landing on the beat; check for hidden camera cuts in a
  source take.
- **Rhythm:** 125 BPM, 40 beat-steps (19.2 s): a 7-step hush, an 808 stutter on step 7, the drop on step 8, then
  2-step slots on the 808's 3-on/1-off blocks, a 4-step calm bar for the title, a 3-step end into the loop.

**Previous speedster standard (user-approved 2026-11-15): `edits/still_friends`.**
The Flash × "ARE WE STILL FRIENDS?" v8 (the user's words: "This edit is adequate, make it a standard"). Like every
"adequate" standard, it is **the floor, not the target**. Start with `new_edit.py <name> ... --from still_friends`
(13 slots; carries MBLUR, BUMP, LETTERBOX). What it established, learned over 8 versions (see the preference log):
- **Cinematic camera techniques beat pasted graphics** for the big moments: a zoom-through (`zoomthru`) that carries
  one camera move across the drop, a speed ramp with a whip (`speedramp`), a lightning iris (`boltiris`).
- **Anchor Flash graphics to the real suit emblem** in the footage (found as the brightest chest blob).
- **A graphic into a transition** works when it's a real artefact from the show: the 2024 FLASH MISSING newspaper with
  a camera move to the Iris West-Allen byline (`futurepaper`); the gold trail drawing the bolt (`trailbolt`).
- **Loops: a world that holds the whole edit**, given ~1.4 s: the 3-D flight down a corridor of memories (`memtunnel`).
- Rejected along the way: blue arcs over a face, glowing-eyes shots, dust/particle disintegration, abstract remnants,
  a red match cut, a comet pass, drawn-emblem graphics, whip-pan and lightning-strike loops.
- Don't run solo revision rounds; deliver and wait for feedback.

**Earlier speedster standard (user-approved 2026-11-10, with a caveat): `edits/flash`.**
`edits/flash/config.py`, The Flash × "SLAUGHTER HOUSE" v3, is the standard for edits about powered
characters (speed, lightning, energy). Start one with:
```bash
python edit/tools/new_edit.py <name> --song media/<song>.mp3 --section media/<name>_section.json --from flash
```
The template includes the beat lists (`KICKS`, `SNARES`) taken from the new section.

What it is:
- **Section:** the first drop plus its riser bar, 8 bars (64 half-beats); the riser launches the loop back into the drop. Use this instead of the last chorus when the song is a drop-based track (phonk, EDM).
- **Rhythm:** first cut at 4, then 2-2-2-4-2-4-2-4-2-2-3-3-2-2-2-4-2-4-2-4-5 half-beats.
- **Transition order:** speedlines → whip → blur → spin → **emblem** (drawn, animated) → whip → cut → **phase** → cut → cut → punch + eye gleam + vertical whip → blur → cut → blur → **strike** → cut → cut → punch + whip → **red** → cut → punch + dip → **boltsplit** loop.
- **Fill:** bumps on kicks, colour hits on snares, gold afterimages on running and flying shots, blue arcs on the tech shot, shockwave ripples on the riser hold.
- **Grade:** muted with red and gold kept (sat .45, rk 1.0, yk 1.0); dark shots lifted (gain 1.3–1.6).

**Caveat (the user's words: adequate, "still not quite up to the quality I'm pursuing").** Treat it as the minimum, not the target. Every new powered-character edit should try to go beyond it, and say how. Known gaps to work on:
- Sources are 720p, upscaled 2.7×. Ask for 1080p or 4K packs.
- Effects are procedural: lightning, speed lines and ripples are cleaner than before but not at After Effects asset quality. Push toward richer graphics (layered glows, motion blur on graphics, depth and parallax, particles that interact with the footage) and crafted, drawn animations like the emblem, which the user preferred.
- Sound effects are synthesized and their level is unverified by ear. Ask the user to check the mix.
- Faces are smaller in frame than in the Dexter standard (41% against 55%), because speed shots are wider.
Ask the user, early, for a reference of the quality they're after when starting a new edit of this kind.

**Flagship candidate (built 2026-11-10, awaiting the user's verdict): `edits/less_i_know`, Dexter × "The Less I Know The Better".**
The user asked for the best Dexter edit yet, one that sets a new standard. If they approve it, make it the Dexter standard in place of Hold On (update `new_edit.py` TEMPLATES and the slot roles). What it added beyond Hold On:
- **Sharper footage:** ML upscaling at extract time (`extract.py --sr`, Real-ESRGAN general-x4v3 on CPU, about 3–4 min per shot, about 70 min for 19 shots). Weights go in `media/models/` (see `edit/sr.py`). On identical frames it scores about 3× bicubic on a fine-detail measure (partly the model's own sharpening; visually, edges are cleaner and there's no compression blocking). Run the fast extract first to plan and preview, and `--sr` only once the shot list is settled.
- **Kinetic lyric typography** (`TEXT` in the config, drawn by `edit/typo.py`). Word timing comes from vocal-stem onsets (`rea-video stems` on the section, then onset peaks). Entrances: type, pop, slide, forever (slow letters with widening tracking on a held note), glitch, impact (a huge word slams in with a flash and colour split). Exits: fade, cut, blur, scatter. White on a black stroke with soft shadow; keywords in red. This overrides "no captions" only when the user asks for references with lyrics, as voidfx's own Passenger edit has.
- **Black-and-white grade with selective red:** `sat=0`, `rk=1`, `rth=0.22` (strict red key: only blood, red light and the red string keep colour, not skin; orange is rejected). Raise `rth` on a shot whose skin turns pink.
- **Section:** bridge into chorus, 10 bars (`sections.py --start S --bars 10`), the same stretch the voidfx reference uses (`beatgrid.py --ref` found it at correlation 0.95).
- **New drawn transitions:** `ink` (black ink blooms in from the edges with droplets and a wet rim, then parts onto the next shot), `orange` (a drawn blood-orange slice spins in, lands with a squash and a juice spray, then its segments open onto the next shot as the camera dives in), `slices` (knife cuts slash down the frame, then the strips fall away), `syringe` (a drawn M99 syringe is pushed at the viewer, the plunger goes down, the world swims, the eyelids close with red glowing through, and the next shot blinks awake).
- **New overlays:** `dust` (light-catching motes in 3 depth layers), `glint` (4-point star glints on specular highlights, pulsing on hits), `ghost` (glowing outline doubles drifting off the subject, the voidfx signature), `trails` (psychedelic frame echoes).
- **Result:** `dexter_less_i_know_edit_v1.mp4`, 20.51 s at 60 fps, 80.6 MB; hard cuts 1–12 ms from the beat; no frozen frames.
- **Sound for every new piece:** ink splats, juice, knife shings, syringe tick, rubber squeak, heartbeat and woozy downer; ticks, shimmer, zaps and an impact boom on the lyrics.

**For another character:** keep the slot structure, rhythm, arc and big-hit placement. Swap the Dexter-signature transitions (knife, scope, plastic, polaroid) for shape transitions built from that character's own signature objects.

**Reproducing the standard:** `bash scenepacks/fetch.sh dexter`, then put the song at `media/hold_on.mp3` (it isn't in the Drive manifest, so the user must supply it again), then `bash edit/build.sh edits/hold_on`.

## The style, as rules

**Format**
- 1080×1920, 60 fps, exactly the chosen section (8 bars; 19.2 s at 100 BPM in the standard), H.264 (x264 medium, film, crf 18), AAC 256k.
- Music only. No captions, titles, watermarks or voice-over.
- It must loop: the last transition reveals the first clip.

**Timing (the most important part)**
- Get the song's beat grid with `edit/tools/beatgrid.py` and cut **only on half-beats**.
- Clip lengths come from {2, 3, 4} half-beats. At ~95 BPM that is 0.63 / 0.94 / 1.26 s.
  - Allow at most one longer hold (5–6 half-beats) in the back third, as a breather before the ending.
  - Never use two 4-half-beat clips in a row; vary 2-3-4 so the rhythm reads as edited.
- Aim for about one cut per second: 20–24 clips in 22 s.
- Hard cuts, blur dissolves, whips and punch-ins land **exactly** on the grid point.
- Wipes start on the grid point and are centred up to 0.13 s after it, so the motion "lands" just after the hit.
- Put the heaviest transition (red flash with rings, or a punch-in with a low hit) on the strongest drum hit. `beats_strength` in the beatgrid output shows which hits are strongest.
- Default section: if the user gives a reference edit that uses the same song, use `beatgrid.py --ref` so the exact section is reused. Otherwise run `tools/sections.py`. It picks the **last chorus with full drums, 8 bars long**, and makes the video exactly 64 half-beats so it loops musically: the closing fill lands back on the chorus downbeat. Tell the user which time range was picked and why.
- Before planning, list the loudest half-beats (`sections.py` prints them). Put the big transitions (glass, blood, red, punch-ins) on those, and keep cuts on beats, using lengths of 2 and 4, unless a 3+3 pair is wanted for syncopation.

**Clip selection**
- One character as the sole subject. Mostly close-ups and extreme close-ups of the face; a medium or wide shot only every 3–5 clips, for air.
- Prefer moments with a change inside the clip: a head turn, a look to camera, glasses going on, a smirk forming. Set the in-point so that change happens inside the slot.
- Alternate light and dark, and warm and cool, from clip to clip. Don't put two clips from the same scene next to each other.
- Open on a strong, well-lit face. End on a still, looking-off shot that the loop transition can grow out of.

**Framing and motion**
- Use 9:16 crops that track the face (`extract.py` uses the YuNet face detector).
- Use `z` > 1 to tighten wide source shots.
- Every clip has a slow push-in of 5–8% over its length (`push=(1.00, 1.06)`), or a slow pull-out (`(1.06, 1.00)`) at most once in a row. Never a static frame, and never camera shake.

**Grade**
- Muted and cool: saturation 0.3–0.6, contrast 1.10–1.2.
- Reds are protected and stay vivid (`rk` up to 1.0). This is the signature look: grey world, red blood.
- Lift dark shots with `gain` instead of leaving them muddy (1.2–1.45 on night shots).
- Finishing is always on: soft bloom, vignette and fine grain (`fx.finish`). Teal goes into the shadows.
- Use full-frame colour (red or green tint) only as a transition beat, never as the base grade.

**Transitions: themed to the footage**
Almost every cut is hidden. Pick transitions by what is in the clips: foliage → leaf wipe, lab or forensics → glass slide or blood, camera → Polaroid flash, water or boat → water rise, fire → smoke and embers. Keep about 3–4 plain hard cuts in the second half so the big transitions hit harder.

| `out=` name in config.py (overlay `fx=`) | Use for | Length |
|---|---|---|
| `leaf` (`out_opts` ang, seed) palm or fern frond wipe | outdoor and green shots | 0.30 s |
| `blur` defocus dissolve with zoom | the neutral glue between big moves; use 3–4 times | 0.30 s |
| `knife` Dexter's carving knife thrusts in (drop shadow, edge glint); the blade is a window onto the next shot; the camera dives into the blade until it fills the frame | a Dexter signature moment on a loud snare | 0.64 s |
| ~~`shatter`~~ glass shatter. **The user disliked it; prefer `knife` or another character-themed shape transition.** | | |
| ~~`glass` + `fx=['streaks']`~~ light streaks and glass-edge wipe. **The user disliked the glow; don't use it unless asked.** | | |
| `smoke` rising smoke and embers | fire, heat, anger | 0.45 s |
| `dip` (`fx=['fringe']` on macro shots) quick dip to dark | into macro or extreme close-ups | 0.27 s |
| `scope` (`out_opts` px, py = the blood/evidence position in the outgoing shot) dive into it, microscope eyepiece with drifting blood cells and a 40x reticle, pull back out into the next shot | forensic or lab shots, a blood slide, evidence | 0.78 s |
| ~~`slidewipe` + `fx=['slides']`~~ floating slide graphics. **The user disliked it; use `scope` for forensic moments.** | | |
| `blood` blood pours down, then drains to reveal | the mid-edit climax | 0.6 s |
| `spin` spin with rotational blur | disorientation, into an upside-down shot | 0.34 s |
| `polaroid` flash, then the frame becomes a Polaroid that drops away | camera or photo moments | 0.66 s |
| `drops` blood spatter blots | violence, the spatter wall | 0.46 s |
| `whip` (`out_opts` d=±1, vertical, dur, amount) horizontal or vertical whip blur | fast energy; alternate the direction | 0.14–0.20 s |
| `punch={}` on the incoming shot (z, flash, dur) hard cut with zoom-in and slight flash | a strong hit on a cut | 0.18–0.20 s |
| `confetti` a curtain of red/blue/white/gold parade confetti falls and reveals the next shot behind it; pieces flutter and settle | parades, celebrations, crowds, any joyful beat before a dark shot | 0.6 s |
| `red` red flash with concentric rings | the single strongest hit | 0.5 s |
| `plastic` a sheet of kill-room plastic wrap drags across, refracting and glinting, and the next shot is behind it | kill rooms, dark shots, near the end before the breather | 0.7 s |
| ~~`water`~~ water rise. **The user disliked it; use `plastic` or another new graphic transition.** | | |
| `iris` blood drop falls and swells into a lens showing clip 1 | **always the last transition: the loop** | 0.7 s |
| `cut` plain hard cut | 3–4 in the second half | 0 |

**The Flash kit** (first used in `edits/flash`). Lightning is drawn procedurally (`bolt_path`, `bolt_tree`, `draw_bolts`: gold core and glow; `BLUE_GLOW` for Speed Force blue).

| name | what | use for | length |
|---|---|---|---|
| `speedlines` (`out_opts` d=±1) | the frame smears sideways into golden speed streaks, and the next shot resolves out of them | a speedster taking off; the opening | 0.36 s |
| `phase` | Speed Force vibration: RGB-split ghost copies shake, a pop, then it phases into the next shot, with small arcs | a loud hit mid-edit | 0.40 s |
| `emblem` | **drawn Flash emblem (`draw_emblem`), rendered procedurally every frame so it stays crisp at any zoom**: the gold ring draws itself on with a spark at its head, the pearl disc pops in, the bevelled gold bolt strikes down into place (flash and arcs), a glint sweeps the metal, then the camera dives into the bolt's wide centre, rotating its long axis upright, into the next shot. Bevels come from analytic and distance-transform normals with gold Blinn shading. | the signature moment on the loudest early hit | 0.60 s + 0.36 s |
| `emblem_real` | (older) built on the real chest emblem in the outgoing shot (found by brightness, followed by template matching near it): a light sweep crosses it, lightning leaps off its rim, the camera pushes in on it, it flashes on the hit, and the next shot opens out of the emblem's own shape as the camera dives in | the signature moment on the loudest early hit; the outgoing shot must show the emblem | 0.80 s charge + 0.32 s |
| `strike` | a lightning leader draws down the frame, then strikes; the frame tears open along the bolt with a glowing edge | a shot of throwing lightning; a loud hit | 0.52 s |
| `boltsplit` (loop) | a lightning-bolt seam draws across the last shot and burns, then the two halves fly apart along it with motion blur, and shot 0 is behind them | **loop ending for speedsters** | 0.52 s |
| ~~`tunnel`~~ Speed Force tunnel loop. **The user found it loose; use `boltsplit`.** | | |
| `fx=['eyes']` | a brief, subtle gold gleam in the eyes on the hit (small core, soft glow, short glint; no arcs), on YuNet eye landmarks | a cowl close-up with a punch-in. **Keep it subtle: the user found glowing eyes with lightning too much.** | about 0.3 s |
| `fx=['crackle']`, `['crackle_blue']` (arcs over the top of the frame, Speed Force blue) / ~~`['crackle_build']`~~ (the user disliked the loose wandering arcs on the last hold) | lightning arcs crawl over the shot; `_build` grows with the shot (put it on the riser hold before the loop) | charged-up shots; the last hold | the whole shot |

Fill-the-dead-space overlays (any edit; config `KICKS` / `SNARES` are half-beat indices from `sections.py`):
- `fx=['ripple']`: Speed Force shockwave rings (refraction plus a thin blue edge) on each kick or snare inside the shot, growing toward the shot's end. Use it on a riser hold before the loop.
- `fx=['bump']`: a +4.5% zoom bump on each strong kick inside the shot (shot 0 holds it through the loop tail, so the seam matches).
- `fx=['rgbhit']`: a colour-split kick on each snare.
- `fx=['echo']`: gold speedster afterimages of earlier frames (running or flying shots).
- ~~`fx=['sweep']`~~: a warm light sweep across a hold. **The user disliked the gold shine over a face; don't use it.** Use `ripple` on holds instead.
Use them on holds of 3 or more half-beats that have no transition.

Lightning is drawn crisp: a white-hot core, a tight inner glow and a soft outer glow, with low displacement. Avoid thin wandering arcs.

Blue-sky kit (first used in `edits/blue_sky`, Flash × Mr. Blue Sky):
- `sunburst` (`out_opts` sx, sy = sun position): a drawn sun rises from a corner with 16 rotating rays, a corona, an anamorphic streak and hexagonal lens ghosts; the light floods white and the next shot develops out of the glare. Use it on sky shots.
- `clouds`: a lit cumulus bank (height-field shading, warm crowns, blue-grey bellies, silver lining, two parallax layers) rolls across, with the next shot behind it.
- `runby`: the hero crosses the frame as a lightning comet (white-hot head, red-gold tail, lightning in the wake, wind smear), revealing the next shot in his wake.
- `clock` (loop): a drawn clock with lightning-bolt hands pops in, spins backwards faster and faster while the world swirls, then its face opens and the camera falls through it into shot 0. "Time rewinds" to loop; good for speedsters.
- Section note: when the chorus finder is unreliable (long instrumental outros), map vocals with `rea-video stems`, then pick the 8 bars of the strongest full-band vocal stretch that end at a section change.

Duality kit (first used in `edits/new_person`, Dexter × New Person, Same Old Mistakes):
- `kaleido`: the frame folds into a turning 8-way kaleidoscope with colour fringes and unfolds into the next shot. Psychedelic; good for Tame Impala-style songs.
- `tape`: layered yellow "CRIME SCENE DO NOT CROSS" tape whips in lengthwise until it covers the frame, then rips fully clear.
- `rorschach`: a symmetric ink blot opens from the centre fold with an ink rim; the next shot is inside it.
- ~~`strings`~~ (the user disliked it as an opener): blood-spatter string analysis. Stains splat around the frame, pinned red strings shoot to the point of origin and twang taut, then the frame bursts open from that point. A strong Dexter opener.
- `bag`: the frame shrinks into a drawn EVIDENCE bag (header label, plastic sheen, zip), a red seal sweeps the zip, and the bag falls away onto the next shot.
- `crown`: a glossy blood drop falls, hits, throws a crown of spikes and droplets, and the spreading pool becomes the next shot.
- ~~`bloodwater`~~ (the user disliked it): the frame goes underwater (tint, caustics, wobble), crimson clouds bloom with bright wispy edges, then thin out onto the next shot.
- `newspaper`: a drawn front page (MIAMI TRIBUNE, BAY HARBOR BUTCHER STRIKES AGAIN, subhead, columns) spins in and slaps down, then the camera pushes into its halftone photo of the next shot, whose dots dissolve into colour as it fills the screen. The headline auto-fits the page.
- `badge` (opener): Dexter's drawn lanyard ID badge (Miami Metro Police, Forensics, name, title, barcode) drops in and swings to rest, a glint crosses the laminate, then the camera pushes into the 9:16 photo window, which plays the next shot 1:1 at full zoom.
- `slidebox` (loop): the last shot shrinks into the blood drop of a glass slide, pull back to the rosewood slide box (one labelled slide per shot of the edit), race up past them all, then dive into slide No. 01's drop, which is shot 0. The edit becomes his trophy collection.
- ~~`photo`~~ (the user disliked it as an opener): a forensic camera viewfinder (brackets, case number, REC, ISO line, scale) frames the shot, focus pulls, six aperture blades snap shut, flash, and they open on the next shot.
- `casefile`: a manila case-file cover (typed MORGAN, DEXTER tab, CONFIDENTIAL stamp) swings shut on its hinge, then opens onto the next shot.
- Fill overlays (graphics on holds, timed to the shot's first hits). **The user did not want the stamps or markers in New Person (they don't dislike them, just not there). Use them sparingly and only where they fit.** `stamp:TEXT` (a worn red rubber stamp slams in, e.g. SUSPECT, CLEARED, GUILTY, CASE CLOSED, telling a story across the edit); `markers` (yellow numbered evidence tents pop in on hits; numbering continues across shots); `idbox` (forensic face-lock brackets snap onto the face and track it, with typed SUBJECT and MATCH readout).
- `blinds`: drawn Venetian blinds tilt shut top to bottom (lit slats, sun bars through the gaps), then tilt open onto the next shot. Noir.
- `rewind` (loop): the whole edit plays backwards at speed with a VHS look (row jitter, tracking band, chroma bleed, scanlines) and lands exactly on frame 0. Use it when the song is about repetition.
- ~~`mirror`~~ (the user disliked it): the face folds into a perfect mirror double (two faces), a light seam splits it, and the halves swing open like perspective doors.
- Rhythm note: when the kick falls on odd half-beats, cut in 3-3-2 groups so every kick gets a cut.
- Footage note: all stored packs are really 720p. The user asked for 1080p clips without AI upscaling, chose "720p, no AI" when told no 1080p exists, and asked for efficiency. Default to plain extract (no `--sr`) unless asked; ask for 1080p+ packs when quality matters.

Grade option `yk` (yellow keep) keeps gold, orange and lightning saturated in a muted grade, the way `rk` does for red. The Flash look is `sat .45, rk 1.0, yk 1.0`.

Other overlays: `fx=['leak_bubbles']` (red light leak and drifting particles) on a long hold before the ending.

Follow the reference's arc:
- **Opening:** two organic wipes.
- **First third:** effects build up (glass, smoke, slides).
- **Middle:** the blood climax.
- **Second half:** quicker spins, flash, spatter, whips and hard cuts.
- **End:** one breather hold, then water and the loop.

Don't reuse the same big transition twice in one edit. Blur, whip and punch can repeat.

**Sound**
- Use the song section untouched: original speed and pitch, peak normalised to about −1.5 dBFS.
- Add synthesized SFX (`audio.py`) only under transitions: whooshes on wipes, a shutter on the Polaroid, splats on spatter, a low hit on the red flash and punch-ins, bubbles on water. Keep them about 20–25 dB under the music. They should be felt, not noticed.

**Dexter kit IV: "X Gon' Give It To Ya"** (`edits/x_gon` v2). Street-crime objects that act out the hook's words. Every graphic is drawn per frame (no stock assets).

| name | what | lyric / use | length |
|---|---|---|---|
| `sub` | a subwoofer (gunmetal basket, bolts, rubber surround, cone, glossy dust cap with a red X, "XG-15 2000W" plate) rises over the shot and pumps on the beat with pressure rings; the cap blows out and the camera dives through the cone | opener, the bass | 0.55 + 0.30 s |
| `ducttape` | three silver duct-tape rolls ("DUCT TAPE 48mm x 55m" on the core) roll across in alternating directions, taping the shot shut; strips are ripped off on the hit | "ROLL" | 0.40 + 0.36 s |
| `mugshot` | booking camera pre-flash, then POP; the next shot appears as a mugshot (bleached flash, height chart, "MORGAN, DEXTER" board pushed up into frame) | "POP" | 0.26 + 0.48 s |
| `xslash` | a blade carves a giant X in two slashes (white-hot, cooling to bleeding gashes); the four wedges fall away | "X gon' give it to ya" | 0.32 + 0.40 s |
| `cuffs` | a handcuff (bow, toothed strand, lock box, chain) swings round the face, ratchets shut, the world outside darkens, the camera dives through the ring | after the X | 0.42 + 0.36 s |
| `luminol` | lights out, a UV torch sweeps the frame and luminol makes hidden spatter glow blue; the scene flares into the next shot | phrase downbeat (loudest hit) | 0.45 + 0.35 s |
| `rollup` | the shot is a print that rolls itself up from the bottom (evidence-photo printing on its back) | second "ROLL" | 0.40 + 0.14 s |
| ~~`bulb`~~ bare bulb that pops into shards. **The user disliked the light-breaking animation; use `target`.** | | | |
| `target` | a shooting-range target (MIAMI METRO POLICE, B-27 silhouette, LANE 07) is run up to camera; POP POP POP: three shots punch ragged, powder-burned holes with torn white edges (the next shot shows through), then it is yanked back down the range and fades | second "POP" | 0.52 + 0.42 s |
| `spray` | a red X spray-painted in two strokes (overspray, sheen, runs dripping); the X swells open onto the next shot | second "X" | 0.42 + 0.35 s |
| `vinyl` (loop) | (v3: fast ease-out pull-back plus a 34-degree turntable tilt, so it reads as a record within a few frames; the user couldn't tell it was a record in v2) the last shot shrinks into the photo label of a spinning record on a turntable (strobe-dot platter, "SIDE A · MIAMI METRO RECORDS" label), the tonearm drops the needle, the record is scratched back (the label becomes shot 1), the camera dives into the label | loop ending | 0.85 + 0.10 s |

**Song-tailoring method (from X Gon'):** separate the vocals (`rea-video stems` on a short clip of the section), transcribe the vocal stem with word timestamps (`faster-whisper` `small.en`, `word_timestamps=True`, pass the known lyric as `initial_prompt`; feed audio as an array), then put each key word's transition cut on the half-beat nearest the word. If the hook is two identical phrases, mirror the plan: the same word gets a different object each time. Add sparse lyric hits with `TEXT` (impact/type/pop, keywords red) on punch-in shots only.

**Dexter kit V: "The Kill Ritual"** (`edits/fragment`, "fragment" slowed; phonk-style riser + drop). Every transition is a step of Dexter's ritual; all drawn per frame.

| name | what | use | length |
|---|---|---|---|
| `saw` | a spinning bone-saw blade (teeth, carbide tips, expansion slots, "MORGAN · BONE SAW" ring text) drops in and rips down through the shot with sparks, red mist and a glowing kerf; on the drop the halves burst apart (shake + flash) | the drop | 0.42 + 0.36 s |
| `ziptie` | a black zip tie ratchets tight round the frame's waist in three clicks (the frame cinches like a sack), the tail is snipped and it springs back as the next shot | quick hit after the drop | 0.36 + 0.24 s |
| `toolroll` | Dexter's leather tool roll unrolls (scalpel, boning knife, cleaver, M99 syringe in stitched straps), a glint runs along the steel, the camera dives into the brushed cleaver whose reflection is the next shot | mid-drop | 0.46 + 0.40 s |
| `fingerprint` | a MIAMI METRO fingerprint card slaps in, an inked thumbprint (whorl core, arches, ridge breaks) spreads on it, the camera dives into the whorl as the ridges spin open onto the next shot | a loud phrase hit | 0.40 + 0.42 s |
| `bag2` | glossy black contractor-bag plastic gathers in pleats and swallows the shot into its shrinking mouth, a red drawstring cinches it shut, a blade slits it and the next shot spills out | before a dark reveal (works after a gloves/bag shot) | 0.45 + 0.40 s |
| `projector` → `click` → `lightsup` (+ shot flag `projected=True`) | lights out (fluorescent stutter), the kill-room slide projector throws the next shots onto plastic sheeting (warm lamp, folds, dust), carousel clicks between slides, then the projection pushes in and the lights slam on | a 3-cut set-piece on dense hits | 0.30+0.10 / 0.06+0.10 / 0.12+0.25 s |
| `flatline` (+ fx `ekg`) | heart-monitor trace over the shot beating on the hits ("HR 128"), then it flatlines ("HR --"), the picture drains green and collapses to a line like a CRT switching off; the next shot snaps open out of the line | the last big hit before the end | 0.30 + 0.28 s |
| `frost` (loop) | frost grows in from the edges (60-degree branching ice crystals over frosted grain, the picture cold and blurred behind it), then a palm wipe clears a streak to the first shot (the Ice Truck Killer) | loop ending | 0.90 + 0.10 s |
| fx `pulse` | a red heartbeat vignette on the strongest kicks | menacing shots | per kick |

**Dexter kit VI: "Miami Night Drive"** (`edits/perfect_girl`, Mareux "The Perfect Girl"). Deliberately restrained: six cinematic, physical graphics from a night drive; the rest is cuts and one whip.

| name | what | use | length |
|---|---|---|---|
| `pass` | a palm trunk passes right in front of the lens (bark scars, pink/cyan neon rim light, defocused); the next shot is behind it on its trailing side | an early, quiet transition | 0.18 + 0.18 s |
| `outrun` | on the drop the camera tilts down off the shot onto the synthwave horizon (striped sun, neon grid racing at the lens), the sun pulses on the crash, then it tilts back up into the next shot | the drop of a synthwave/retro track | 0.30 + 0.36 s |
| `window` | a tinted car window (door trim, chrome strip, rubber seal) rolls up over the shot with neon reflections sliding across the glass, then rolls down into the next shot | into a driving shot | 0.40 + 0.32 s |
| `streetlights` | warm sodium light sweeps down over the shot three times on the beat, like driving under lamps; the last flares into the next shot | over a car or night shot | 0.52 + 0.22 s |
| `wiper` | rain beads up on the windshield (each drop a small lens), then the wiper sweeps across on the crash and the next shot is clear behind it | the crash | 0.42 + 0.24 s |
| ~~`outrun`~~ (v1) the horizon alone. **The user: "doesn't do anything inside of it".** Use `sunwindow`. | | | |
| `sunwindow` | tilt down onto the outrun horizon where the striped sun is made of the next shot (framing the face line); the camera flies over the racing grid, the sun rises and its stripes part, and on the drop it fills the frame as the shot | the drop | 0.40 + 0.30 s |
| ~~`streetlights`~~, ~~`wiper`~~ **the user disliked both (too plain / the water drops).** | | | |
| `mirror2` | a rear-view mirror swings down (glossy housing, silver-rimmed glass, no text); its glass shows a wide band of the next shot at the face line, feathered into a soft dark reflection; eased dive into the glass | mid-edit, out of a car shot | 0.40 + 0.40 s |
| `flaps` | split-flap departure board: 8 modules x 3 columns with dark gaps; module by module the top flap falls over its hinge (lit edge, shadow) and the next shot clacks into place | the crash | 0.20 + 0.25 s |
| ~~`sunwindow`~~, ~~`mirror2`~~, ~~`flaps`~~ **v2 pieces the user still found subpar / lackluster; replaced in v3.** | | | |
| `neontrace` | the shot darkens as its own outlines (Canny on a smoothed frame, specks removed) are drawn on as neon tubes (pink top to cyan bottom, white-hot core, glow), with a sign-like flicker; on the drop the outlines switch to the next shot's and it fills in from them | the drop | 0.50 + 0.40 s |
| `rackfocus` | cinematic rack focus: the shot defocuses with a disc (lens) blur so its lights bloom into round bokeh, soft neon bokeh discs drift in front, and the next shot pulls back into focus with a little focus breathing | a calm mid-edit beat | 0.40 + 0.36 s |
| `tear` | the frame rips top to bottom along a jagged multi-octave line with white paper fibres on both edges; on the hit the halves peel apart toward the lens (edges lifting, shadows, scraps) onto the next shot | the crash | 0.14 + 0.32 s |
| ~~`window`~~ (the car window at 0:07, kept by mistake through v3: the user's "8 second" transition) and ~~`rackfocus`~~ **replaced in v4.** | | | |
| `tee` | Dexter's opening credits: a thin white cotton T-shirt is pulled down over the frame (knit texture, face relief pressing through from the frame's own luminance, a curved ribbed hem and its shadow), then pulled off upward onto the next shot | a quiet mid-edit beat | 0.40 + 0.34 s |
| `drain` | opening credits: the frame reddens and swirls down a chrome slotted drain in a white porcelain basin, thin irregular blood trails spiralling in (thick red near the drain, diluted pink outside); the next shot spirals back up out of it | a mid-edit beat | 0.46 + 0.40 s |
| overlays | `LETTERBOX` (config: bars over the opening that open on the drop, and close again before the loop seam); `fx=['passenger']` (the Dark Passenger: a red glowing outline double drifting off him, pulsing on hits); Dexter's narration as small film subtitles in the bottom bar / lower third (`TEXT`, 'type') | Dexter theme on any edit, especially an instrumental song | |
| ~~`tee`~~, ~~`drain`~~, ~~`neontrace`~~ **the user removed them in v5; wanted blatantly obvious Dexter blood transitions instead.** | | | |
| `lensdrop` | in slow motion a glossy blood drop falls toward the camera and splats on the lens (pool, spines, satellites, the picture refracted through it), then runs down the glass onto the next shot | the drop | 0.50 + 0.40 s |
| `castoff` | a blade swing flings a cast-off arc of elongated droplets across the frame; on the beat the arc rips open into the next shot, edges rimmed with glossy blood | mid-edit | 0.30 + 0.36 s |
| `bleed` | thick glossy blood runs down from the top in rivulets until it covers the frame on the beat, then the sheet slides off down the screen onto the next shot | mid-edit | 0.42 + 0.38 s |
| `splatburst` | impact spatter slams onto the frame on a big kick (pool, spines, satellites, small flash) and drips and fades off the next shot | replace a hard cut on the strongest kick | 0.06 + 0.30 s |
| fx `drip` | a slow blood drip runs down the frame edges over a long hold (blood pooled along the top) | the last long hold | whole shot |
| ~~`lensdrop`~~, ~~`castoff`~~, ~~`bleed`~~, ~~`splatburst`~~, ~~fx `drip`~~ **the user removed all the blood spatter in v6** (too much generic blood); one well-thought blood transition is better than several. | | | |
| `trophy` | **the Dexter blood centrepiece:** a drawn scalpel slides in and nicks the cheek, a single glossy bead of blood wells up with the next shot inside it like a lens (dome shading, specular, dark rim), the camera dives into the bead until it fills the frame, then a glass microscope slide presses down (squeezed blood edge, glass edge; the case label was removed at the user's request) and the thin film clears onto the shot | the drop | 0.62 + 0.42 s |
| `carve` | **the carve (emphasised focal point):** a large drawn carving knife (mirror blade reflecting the next shot, ground bevel, honed edge, bolster, black handle, brass rivets) glides across in slow motion with a glint running along it and an anamorphic flare; it swings and slashes diagonally (a white-hot cut line), and on the beat the two halves slide apart with shadows, a flash and a jolt onto the next shot | the focal beat late in the edit | 0.62 + 0.40 s |
| ~~`glove`~~ (replaced in v11: the user wanted it better animated and more emphasised) | **the gloves go on:** the screen becomes a sheet of blue nitrile and a gloved hand presses into it from behind (distance-transform dome for palm and fingers, refraction, latex sheen, stress lines), fingers spreading; on the beat the latex tears open from the palm (ragged hole, matte curled lip, shadow) onto the next shot | a focal moment mid/late edit | 0.60 + 0.34 s |
| ~~`eyedive`~~ (the user didn't like it in v9; replaced by `glove`) | **cinematic focal point:** a slow push on the face accelerates into one eye (YuNet eye landmark, linear-fit track); as the footage softens a procedural iris takes over (polar stroma fibres, crypts, collarette, amber-to-blue-grey, limbal ring, cornea dome, soft curved catchlight); the pupil dilates with the next shot inside it (faint red glint: the Dark Passenger), then a radial-blurred fall through the pupil into the shot | the one focal moment late in the edit, out of a frontal close-up | 0.62 + 0.34 s |
| `codepage` | **Harry's Code:** the shot is a page in Harry's notebook; it turns from the bottom-right corner (shaded crease, the flap's shadow), nearly pauses so the back reads -- handwritten on ruled paper: Harry's Code / 1. Never get caught. / 2. Never kill an innocent. / 3. Be sure. Always be sure. / 4. Blend in. -- then flicks off onto the next shot. Keep the page almost still while text shows, or motion blur doubles it | a Dexter beat mid-edit | 0.40 + 0.40 s |
| ~~`filmstrip`~~ (replaced by `codepage` in v7) | the shot shrinks into a frame of 35mm film (sprocket holes, orange KODAK edge code), the strip rattles up one frame to the next shot with motion blur, the camera zooms back in | mid-edit | 0.36 + 0.36 s |
| `lighttrails` | long-exposure light trails (red tail-lights, white headlights, amber) streak across in curves, flare into a band on the beat, the next shot behind them | night / driving | 0.34 + 0.34 s |
| `panes` | the next shot slams in as three vertical panes from alternating directions, staggered, with motion blur | a strong kick | 0.10 + 0.30 s |
| `_blood(f, mask)` / `_splat(...)` helpers | shared glossy-blood renderer (domed surface, refraction, liquid surface noise, specular, dark rim) and impact-spatter mask generator; reuse them for any blood graphic | | |
| `shades` (loop) | the edit ends on Dexter in sunglasses; the lenses are found per frame (dark blobs) and the track is smoothed; a slow push-in, the first shot surfaces as a reflection in them (curved, cool, a sheen sliding), then an eased dive into one lens with radial motion blur, resolving fully onto the first shot before the lens rim shows (the user liked it and asked for seamless and cinematic) | loop ending, anchored to a real object in the shot | 0.85 + 0.10 s |
| ~~`mirror` (loop)~~ the user wanted the text removed and a different, more creative loop; the mirror became `mirror2` mid-edit. | | | |

**Flash kit VII: "Are We Still Friends?"** (`edits/still_friends`, Tyler, the Creator). Built from `edits/flash`, aimed above it.

| name | what | use | length |
|---|---|---|---|
| `accel` | the particle accelerator: on a near-silence the frame drains to cold blue while a core of light grows and crackles at the centre; on the drop the dark-matter shockwave blasts out (white-hot ring, blue/orange fringes, lightning on its front, refraction) with the next shot inside it, sparks and a jolt | the drop after a hush | 0.74 + 0.46 s |
| `tornado` | Barry's speed tornado: both shots swirl together through the eye (moderate twist so faces still read), wind streaks, thick gold lightning ribbons orbiting, a hot core | mid-edit | 0.40 + 0.40 s |
| `flashtime` | Flash Time: the outgoing shot slows to a stop, the world goes cold blue with frozen motes, a thick gold lightning streak (red under-streak) wipes the next shot in, then time restarts and the motes fall | a running/action shot | 0.48 + 0.32 s |
| `ringpop` | Barry's ring: a gold ring pops in with a glint, the drawn emblem lid hinges open with light rays and sparks, the next shot is inside, the camera dives into the ring | a strong mid-edit hit | 0.46 + 0.40 s |
| `breach` (loop) | a multiverse breach tears open over the last shot (swirling blue rim, crackling arcs, the picture pulled toward it); through it is the first shot; the camera goes through | loop ending | 0.85 + 0.10 s |

**Flash kit VIII** (`edits/still_friends` v3; replaced all of kit VII at the user's request).

| name | what | use | length |
|---|---|---|---|
| `mirage` | through the hush Barry vibrates (red/gold afterimages jitter off him, wider and wider); on the drop the afterimages fan out sideways, speed-blurred and screen-blended, as the next shot settles in | the drop after a hush | 0.74 + 0.46 s |
| `trailbolt` | Barry's gold lightning trail races round and draws the Flash bolt outline; when it closes it flares and fills with the next shot, then swells past the frame | mid-edit, out of a masked close-up | 0.56 + 0.38 s |
| `disperse` | speed disintegration: the shot breaks into gold-edged particles streaming off right in noisy waves while the next shot streams in from the left and assembles (overlapped so there's never an empty frame) | a running shot | 0.48 + 0.40 s |
| `remnants` | time remnants: three tinted, edge-feathered copies of the next shot race in from different directions and lock together on the beat with a gold flash | a strong hit | 0.34 + 0.36 s |
| ~~`remnants`~~ (disliked in v3, with the glowing-eyes shot after it) |
| `phaseslice` | molecular phase: the frame splits into ~26 horizontal bands vibrating sideways (blue-white edge glow, slight colour split), each band snapping to the next shot at its own instant around the beat | a strong hit | 0.34 + 0.34 s |
| `whiploop` (loop) | **seamless speed-out:** gold lightning gathers round Barry, he blurs off right (red/gold afterimages, a lightning trail), and the camera whip-pans after him across a gap (motion blur scaled to the camera's speed) and eases onto the first shot, so the end runs straight into the start. Use this instead of `struck`. | loop ending | 0.70 + 0.30 s |
| `emblemmatch` | **drawn emblem match cut (the drop):** gold lightning traces the Flash ring over the hush, the pearl disc pops in, the bevelled bolt strikes; then the emblem flies down and locks onto the real glowing chest emblem in the next shot (found as the brightest blob in the chest region) with a ring of light | the drop, into a shot with a visible chest emblem | 0.80 + 0.46 s |
| `warp` | light-speed warp: radial zoom blur with gold/white star streaks racing outward, a brief flare on the beat, the next shot decelerating out of the streaks (keep the flare short on bright shots) | out of a fiery/fast shot | 0.40 + 0.36 s |
| `flashpaper` | the future newspaper (CENTRAL CITY PICTURE NEWS, WEDNESDAY APRIL 25 2024, FLASH MISSING / VANISHES IN CRISIS, By Iris West-Allen) spins in and slaps down; the camera pushes into its halftone photo of the next shot (`t_newspaper` with `sprite=`) | a graphic-into-transition beat | 0.62 + 0.36 s |
| `memories` (loop) | Speed Force memories (the Flash version of the Dexter `slidebox` loop): the last shot shrinks into a glowing panel, pull back into the Speed Force where every shot of the edit is a memory panel in a line; race back past them (lightning streams, sparkles) to the first panel and dive in | loop ending | 0.85 + 0.20 s |
| `emblempull` | **the real emblem (the drop):** the glow of Barry's actual chest emblem (next shot, found as the brightest chest blob) bleeds up through the outgoing close-up, brightest light first; on the drop the frame is tight on the real emblem with lightning crawling along its real outline (contours of the bright region) and a ring of light, and the camera pulls back in one eased move to reveal him. Use instead of the drawn `emblemmatch` when a shot shows the real emblem | the drop | 0.70 + 0.50 s |
| `redmatch` | red match cut: rush into the red mask in the fireball (heat haze, radial blur, sparks) until the frame saturates to the suit's red; the next shot pulls back out of its own reddest region | out of a red/fiery shot | 0.34 + 0.40 s |
| `futurepaper` | the 2024 newspaper as in the show (LATE CITY EDITION, Central City Picture News, WEDNESDAY APRIL 25 2024, FLASH MISSING / VANISHES IN CRISIS, By Iris West-Allen, RED SKIES VANISH, horizontal fold): drops in with its own motion blur, the camera pans down the headline to the byline and holds with a focus pull, then sweeps into the front-page photo and dives in. Opts out of MBLUR (`NO_MBLUR`) | the graphic-into-transition beat; needs ~1.2 s before the cut | 1.20 + 0.40 s |
| `boltiris` | a ring of crackling gold lightning closes on the face (YuNet), the world outside going dark, then snaps open past the frame edges onto the next shot and fades | late in the edit | 0.36 + 0.20 s |
| `memories3d` (loop) | the 3-D version of `memories`: panels hang on a curve and yaw toward the lens as the camera races past (far ones defocused), gold rims draw on as the last shot shrinks into its panel | loop ending | 0.80 + 0.22 s |
| ~~`emblemmatch`~~, ~~`warp`~~, ~~`flashpaper`~~, ~~`memories`~~ (replaced in v6) |
| `emblemflare` | **the drop as one continuous move:** the camera keeps pushing into Barry's face while a blue-white point swells at centre throwing rays, radial zoom blur building; at the drop the light opens outward (soft radial reveal) onto the real chest emblem held tight, an anamorphic streak through it and lightning along its real outline, and the camera keeps moving, pulling back to reveal him. Replaces `emblempull` (v7: "more seamless") | the drop | 0.70 + 0.50 s |
| `speedpass` | Barry passes the lens: a glowing point grows into a tapered red-gold comet (speed-line texture, white-hot core) sweeping past the camera, the picture smeared in its wake (soft-edged), natural gold lightning along its flanks, a tight head flare, a jolt; the next shot is behind it. Replaces `redmatch` (v7: "very subpar") | out of a fast/fiery shot | 0.36 + 0.36 s |
| `zoomthru` | **zoom-through (the drop, v8):** the camera accelerates into Barry's eyes (YuNet) with a building twist and radial zoom blur; on the drop it is already deep in the next shot on the real chest emblem and decelerates back out with the same speed and rotation; a soft one-frame flash and a few arcs off the emblem's real outline. One camera move across the cut: the most seamless option | the drop | 0.70 + 0.46 s |
| `speedramp` | **speed ramp (v8):** the outgoing shot drops to ~30% speed (slow push), then ramps to ~3.7x with frame-accumulated motion blur while the camera whips (zoom-covered offset, never a wrapped edge); the next shot arrives mid-whip and settles with a slight overshoot; a gold streak across the cut | out of an action shot | 0.60 + 0.36 s |
| `memtunnel` (loop) | **flight through the memories (v8):** a real 3-D corridor -- the camera flies forward; the last shot swings aside as a panel and rushes past; every other shot hangs on a spiral of panels turned toward the path (perspective-projected corners, depth fog, gold rims), light streaks race outward, sparse lightning between panels; the first shot waits on the axis at the end and grows to exactly fill the frame. Needs ~1.4 s (make the last shot 3 steps) | loop ending | 1.20 + 0.22 s |
| `memories5` (loop) | the memories loop re-animated: one continuous smootherstep camera path (no stop between pull-back and race), an animated Speed Force background (three parallax layers of flowing gold/blue filaments, motes that streak with speed), panels banking up to 45 degrees, lightning leaping between memories, chromatic fringing and blur at top speed, a light sweep on the last shot's glass, converging speed lines into the dive | loop ending | 0.80 + 0.22 s |
| ~~`mirage`~~, ~~`disperse`~~, ~~`phaseslice`~~, ~~`whiploop`~~ (all replaced in v5: the user disliked the opening, the "dust away" particle transition, the 14 s transition and the whip loop) |
| ~~`struck` (loop)~~ (replaced in v4: the user wanted the loop drastically improved and seamless) | the night he was struck: a stepped lightning leader feels its way down toward Barry, the return stroke whites out the frame, two re-strikes strobe, and the first shot comes out of the glare still crackling | loop ending | 0.85 + 0.10 s |


**Flash kit XIII ("Remedy", `edits/remedy`, 2026-11-15).** Built from a reference TikTok (light slabs, collage
panels, a title) on a phonk-style 808 track: the 808 plays 3-on/1-off blocks, so the silent steps carry
anticipation moves and the block starts carry the hits.

| name | what | use for | length |
|---|---|---|---|
| `prism` | **light-slab wipe (after the reference):** the camera slides left while thin tilted slabs of Speed Force light (cyan, gold, white, red; streak texture, white-hot head, coloured glow, tail fading) shoot across off the face line; a wide band carries the next shot in with glowing white edges and opens to the frame; the new shot keeps the slide and settles | the opening; any mid-edit beat | 0.30 + 0.34 s |
| `slab` (`out_opts` col) | glue: one great slab of light sweeps across on the beat, the next shot already behind its tail, with satellite slabs above and below the face | between block hits | 0.12 + 0.14 s |
| `triptych` | **the drop as a collage:** on the 808's three stutter hits (c-0.48, c-0.30, c-0.12) three panels slam in over the darkened shot (the next three shots, each framed on its face, from alternate sides with speed blur, flash and gold gaps); on the drop the middle panel (the drop shot) bursts open to the frame and pushes the others off the top and bottom | a drop preceded by a stutter | 0.50 + 0.30 s |
| `chromasnap` | the breath before the hit: over a silent step the camera creeps in while the colour channels drift apart; on the beat a zoom-blur rush snaps into the next shot, which lands with its channels split wide and slams them together | into a hit after a silent step | 0.44 + 0.28 s |
| `title` | **graphic into a transition:** THE FLASH (Inter Display Black Italic, burnished gold, hot rim, glow, drop shadow) builds over a quiet bar letter by letter, rising out of a baseline with speed blur, THE tracking in above, a glint across the metal; on the pickup the letters become windows onto the next shot and the camera dives into the L's stem (distance-transform deepest point) until the next shot is the frame | the quiet bar before a re-entry | 1.44 + 0.30 s |
| `cortex` (loop) | **the STAR Labs cortex wall:** the last shot becomes one monitor as the camera pulls back; the screens around it flicker on in a ripple, each playing another shot of the edit live, light spilling into the haze; the camera glides diagonally (slight roll) to the screen playing the first shot, a gold trace runs around its bezel, and it pushes in until that screen is exactly the frame | loop ending | 1.25 + 0.20 s |


**Flash kit XIV (Remedy v2, 2026-11-15).** The user found v1 too sparse ("drastically improve... significantly more
animations, transitions... keep up with the beat... don't be outlandish") and the loop underwhelming. v2 leaves no
plain cuts and animates every hit:

| name | what | use for | length |
|---|---|---|---|
| `fx=['slabhit']` | a thin light slab streaks across the top or bottom band (never the face line) on every kick and snare, alternating direction and colour | every drop shot | 0.24 s per hit |
| `fx=['emblempulse']` | on the big kicks and snares the real chest emblem (per-frame brightest chest blob) flares and throws an expanding ring of light | shots with the emblem visible | 0.40 s per hit |
| `fx=['gapsplit']` | on the 808's silent step (config `GAPS`) the frame breaks into three slanted slabs that slide apart with lit seams, drift through the silence and snap back on the next hit; held into a following `shear` | shots containing a silent step | one step |
| `stutter` | flash frames: on the 16ths before the cut the next shot strobes in for two frames (pushed in, colour split), then lands with a settle. In `NO_MBLUR` | into a hit | 0.26 + 0.20 s |
| `shear` | the frame shears along two slanted seams; the bands slide away one after another in alternating directions, carrying the next shot in with speed blur, the seams glowing | after a `gapsplit` silence | 0.20 + 0.22 s |
| `flare` | anamorphic flare: a blue-white source drifts across below the face, streak and lens ghosts brighten, it blooms over the cut and the next shot comes out of the glare | into a calm bar | 0.22 + 0.26 s |
| `collage` | the reference's collage frame: the shot shrinks into a panel, four more pop in on the 16ths (other shots, live, white borders, shadows, blurred ground), the next shot's panel takes the frame on the beat | a loud kick mid-edit | 0.32 + 0.34 s |
| `cortex2` (loop) | **the cortex surge:** the camera hauls back and the last shot becomes the centre monitor of a curved STAR Labs wall (camera swings round the curve, every screen live); a surge of lightning jumps screen to screen outward and each one flashes over to the first shot; the camera rushes back into the centre screen and lands on the start. Replaces the flat `cortex` wall ("underwhelming"). v7 (user asked for "a really cool lightning bolt" here): a hero strike sets off the surge -- a stepped leader (9 steps, branches growing) feels down from above the wall, the return stroke (width 10, branching `bolt_tree`, mapped onto projected world points so it stays pinned to the wall as the camera moves) hits the centre screen, the wall lights up, two re-strikes flicker down the same channel, thunder + boom | loop ending | 1.30 + 0.20 s |


**Flash kit XV (Remedy v3, 2026-11-15).** The user: "diversify the transitions and make them different instead of
the same" (v2 repeated prism, slab, chromasnap, stutter and whip). Rule: **no transition appears twice in one edit**.
The repeats were replaced with:

| name | what | use for | length |
|---|---|---|---|
| `echowhip` | a whip that leaves red-to-gold afterimages of the shot trailing behind it; the next shot whips in trailing its own echoes | out of an action close-up | 0.22 + 0.22 s |
| `burn` | light burn: the brightest parts of a fiery shot (luma + noise matte) flare and burn through first, a white-hot gold edge eating outward to the next shot | out of a fire/lightning shot | 0.30 + 0.20 s |
| `flip` | the frame is a card turning on its vertical axis in perspective, a glint down its edge when side-on on the beat, the next shot on the back | a mid-edit beat | 0.20 + 0.24 s |
| `greyshock` | over a silent step the colour drains out from the edges in; on the beat the black-and-white shot slams in on a ring of radial displacement from his face | into a black-and-white shot | 0.46 + 0.30 s |
| `strips` | vertical strips fall away from the centre out (speed blur, lit edges), the next shot behind -- colour returning after a grey shot | out of a black-and-white shot | 0.18 + 0.22 s |
| `emblemlock` | push into the real chest emblem (`_emblem_low`: brightest round near-white blob in the lower half) as it glows; the next shot opens out of that emblem in an expanding ring of light, its own emblem locked onto the spot, then the framing eases back | emblem shot to emblem shot | 0.30 + 0.20 s |


**Flash kit XVI (Remedy v5, 2026-11-16).** The user asked for the 0:17 transition (`emblemlock`) to be replaced by
"a unique and creative transition that is animated well and is visually appealing".

| name | what | use for | length |
|---|---|---|---|
| `prismglass` | a faceted glass prism glides in on the silent step, turning, and settles clear of the face; it is a lens -- the next shot's face is framed and refracted inside it (channels dispersed along the glass, three lit facets, ridges, caustic lines), spectral fringes on its edges, a glint running round the perimeter, a soft shadow and a faint rainbow cast on the outgoing shot; on the beat the camera dives into it (smootherstep log-zoom) and the lens framing opens into the full next shot | the last transition before the loop; any calm beat in a prismatic-light edit | 0.48 + 0.20 s |


**Flash kit XVII (Remedy v6, 2026-11-16).** The user swapped the prism for "a wonderfully animated, visually appealing
emblem transition... trace his actual emblem and have lightning effects... smooth and cinematic".

| name | what | use for | length |
|---|---|---|---|
| `emblemtrace` | **the real emblem traced:** `_emblem_shape` finds the emblem in the footage (white disc = min enclosing circle of the near-white blobs, the bolt = the largest dark contour inside it); it is detected every 2 frames across the window and a robust quadratic path is fitted to its centre and radius, so the camera lock-on glides (smootherstep zoom until the disc is 25% of the width, kept inside the frame). A spark traces the real ring, then the real bolt outline (resampled from its top), white core + gold glows, lightning snapping off the head; the traced emblem charges (disc glow, arcs hugging the ring); on the beat it bursts into a window onto the next shot whose own emblem is held in the same place and size, then eases out to its framing while lightning rides the opening rim. In `NO_MBLUR` | emblem shot into emblem shot; the outgoing shot must show the whole emblem (use `frame='wide'` and `valid=` to stay clear of hidden source cuts) | 0.48 + 0.20 s |


**Dexter kit IX ("Phantom", `edits/phantom`, 2026-12-21).** A 140 BPM drill beat whose 808 goes silent for one step
every bar (config `SILENT`); the kit is the kill room, with Dexter as the phantom.

| name | what | use for | length |
|---|---|---|---|
| `lampswing` | **the drop as the kill-room lamp:** a bare bulb on its cord swings in from the left; its pool of light (`_lightmap`) lights him while the rest sinks into shadow; overhead on the drop it flares and its light opens onto the next shot, then swings on out | the drop out of a dark hush | 1.00 + 0.60 s |
| `fx=['flicker']` | on the 808's silent step the kill-room light dips, catches, dips and comes back on the next hit (never near-black) | shots containing a silent step | one step |
| `lenswipe` | blood on the lens: on a silent step a glossy crimson smear hits the camera glass (picture refracted and reddened under it, thrown droplets) and creeps down; on the beat a white cloth sweeps across and leaves the next shot behind it (his clean-up) | the one blood moment | 0.45 + 0.32 s |
| `bodybag` | a zipper pull runs down the frame; the picture parts behind it in a V like a body bag (teeth on both edges, shadowed folds), then the flaps fall away | a bar downbeat | 0.30 + 0.35 s |
| `phantom` | the shadows swallow the frame darkest tones first (a red Dark Passenger glow on the edge of the dark), then the next shot returns highlights first | into a shot with strong highlights (a slide held to the light) | 0.40 + 0.40 s |
| `caseboard` (loop) | the last shot is a print on his case board: the camera pulls back over cork, every shot of the edit pinned with red pushpins and joined by red string, rolls along the string to the first shot's photo and pushes in until it is the frame (string fades as it lands) | loop ending | 0.92 + 0.18 s |


**Kit X ("Phantom" v2, `edits/phantom2`, 2026-12-21).** The remake after v1 was asked for "more transitions and graphics and
just better overall" plus sound effects: 17 shots on the eighth-note grid, a different graphic on every cut, no plain cuts.

| name | what | length |
|---|---|---|
| `xrayscan` | a scanner bar sweeps down: X-ray band under it, the next shot developed above it | 0.42 + 0.30 s |
| `lampdrop` (drop) | an enamel pendant lamp swings in; its cone rakes the face, then bursts open onto the next shot | 1.05 + 0.62 s |
| `celluloid` | film sticks in the gate, blisters, browns and burns through | 0.30 + 0.26 s |
| `halftone` | red-and-black ink dots swell, re-form as the next face and sharpen | 0.24 + 0.24 s |
| `tileflip` | a wall of tiles flips over in a diagonal wave | 0.24 + 0.30 s |
| `bloodrun` | a thick, lit sheet of blood runs down in fingers and drains off the next shot | 0.34 + 0.32 s |
| `fanblades` | an industrial fan closes the frame on the beat and thins out again | 0.34 + 0.30 s |
| `datamosh` | corrupted surveillance feed re-locks as the next shot (`NO_MBLUR`) | 0.18 + 0.24 s |
| `steeldoors` | steel doors slam on the downbeat (jolt, sparks), then grind open | 0.17 + 0.42 s |
| `thermal` | heat-camera view blooms from one face into the next | 0.26 + 0.28 s |
| `drum` | the picture wraps a steel drum and spins through other shots | 0.28 + 0.28 s |
| `droste` | a dive through red-framed prints nested inside each other | 0.34 + 0.28 s |
| `mercury` | beads of liquid metal swell, merge and resolve into the next shot | 0.30 + 0.28 s |
| `twist` | the shot winds into a vortex and unwinds as the next | 0.24 + 0.26 s |
| `caseboard2` (loop) | cork wall of every shot, red string, a red marker circles the first print, push in | 1.27 + 0.12 s |
| `fx=['slash']`, `['ghosthit']` | config `SLASH` / `GHOST` steps: a knife-cut slips the picture; a red outline jumps off him | 0.25 s |

New config: `MBLUR_N` (sub-frames per frame; 4 removes ghosting), `SILENT_LEN`, `SFX_GAIN`, `DUCK` (music dips under loud effects), `HEARTBEAT`; a slot's `hold=` allows more than 6 steps.


**Kit XI ("Phantom" v3, `edits/phantom3`, 2026-12-21).** One crime-noir language: lamplight, blood, steel, plastic, evidence photos.
`evflash` (forensic camera flash settling into colour), `incision` (a scalpel draws a line that opens), `sheeting` (plastic drawn
across the lens), `bloodbloom` (blood opening in dark water), `lightsout` (the lamp cuts out and returns warm), `evidencewall`
(loop: one 3-D camera move over a lamplit wall of prints, 1.90 + 0.12 s). Config `LOOK = True` adds the shared split-tone and halation.


**Kit XII ("Phantom" v4, `edits/phantom4`, 2026-12-21).** `fx=['cam']` with `cam=(x0,y0,zoom0,roll0,x1,y1,zoom1,roll1)`: an operated camera in
every shot. `fx=['setup']`: a graphic in the outgoing shot announces its transition (focus brackets > `evflash`, surgeon's dashes > `incision`, closing
teeth > `bodybag`, first beads > `bloodrun`, plastic edge > `sheeting`, falling drop > `bloodbloom`, creeping dark > `phantom`, brown-out > `lightsout`,
grease-pencil ring > `evidencewall`). `trackwall` (`ax`, `sg`) tracks or cranes past a wall edge; `roomturn` pans ninety degrees round a corner.
`motes`: parallax dust. `evidencewall` gained notes, plans, tape, print gloss and a swaying lamp. Clips chosen by measured sharpness.


**Kit XIII ("Phantom" v5, `edits/phantom5`, 2026-12-21).** `headlights` (oncoming car flares over the lens), `slats` (venetian blind turns shut, then open),
`knifeshadow` (shadow of a raised knife comes down), `doorlight` (the shot is a door that swings open), `dustprint` (powder swept over a huge print),
`darkroom` (the next shot develops under the red safelight). `fx=['setup2']` adds their lead-ins (street lamps, blind shadows, knife shadow, shaft of light,
print glint, safelight) plus sparks > `lampdrop`, torch > `roomturn`, fan shadow > `trackwall`, test flashes > `evflash`; other cuts fall back to `setup`.
**Rejected: the surgeon's dashed line and `incision`'s lead-in, and the camera focus brackets (the `setup` graphics for `incision` and `evflash`). Do not use them.**

## Workflow for a new edit

The user's stored footage is listed in `scenepacks/README.md` (Dexter S1, S2, S4 and mixes; The Flash S1, S2, S3, S5, all seasons, Blitzkrieg; plus a second voidfx reference edit). If `media/scenepacks/` is empty, run `bash scenepacks/fetch.sh [name-filter]` first. Shot lists are already in `scenepacks/catalog/<name>.json`. Choose the pack that matches the character the user asks for, and mix packs of the same show when one pack is too short. Put other inputs (song, new footage) in `media/`, which is gitignored and never committed. Tools need ffmpeg and `pip install numpy scipy opencv-python-headless soundfile`. The face model comes from rea-video's cache, `~/.cache/rea-video/models/face_detection_yunet_2023mar.onnx`. If that file is missing, get it from `https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx`; its sha256 starts with `8f2383e4`.

1. **Song section:**
   ```bash
   python edit/tools/sections.py media/song.mp3 -o media/<name>_section.json
   ```
   This prints energy per bar, the chorus sections, the chosen section and the loudest half-beats. If there's a reference edit using the same song, use `python edit/tools/beatgrid.py media/song.mp3 --ref media/reference.mp4` instead.
2. **Shortlist footage:** shot lists are in `scenepacks/catalog/`.
   - Score the packs, then make contact sheets of only the strong ones: face > 0.2 of frame height, sharpness > ~150.
     ```bash
     python edit/tools/score.py <pack> [<pack> ...]
     ```
     This writes `media/scores.json`.
   - Then look at 8-frame strips to set in-points:
     ```bash
     python edit/tools/catalog.py media/scenepacks/<pack>.mp4 -o media/catalog/<pack> --strip <ids>
     ```
   - Prefer the sharpest packs. For Dexter, S2 (pack a) and the mixed-season pack score highest.
   - Watch for the same scene appearing in two packs; don't use it twice.
3. **Plan:** write a shot table: clip, in-point, length in half-beats, transition out, with reasons. Show the user this plan before rendering, unless they asked for a finished video straight away.
4. **Configure: start with `tools/new_edit.py` (see The standard), then edit only `edits/<name>/config.py`.** The engine in `edit/` is shared: run it from the edit folder and that folder's `config.py` is used (see `edits/hold_on/config.py` for a full example). Set:
   - media and timing: `SCENEPACK`, `SONG`, `SONG_OFFSET`, `GRID0` and `HALF` (from beats.json: `grid[0]` and `period / 2`), `FIRST_CUT`.
   - `SHOTS`: one dict per clip, with `beats` (2–4 half-beats, one 5–6 hold), `out` (transition name), optional `out_opts`, `fx`, `punch`, `pack=` (to take that clip from a different scene pack), plus `src` in-point, `x` face hint, `z`, grade and push.

   Cut times, transition timing (wipes placed slightly late, per `timing.py`) and every sound effect are derived automatically. Importing the config or timeline rejects bad plans with a clear message: wrong lengths, unknown names, overlapping transitions, or no `iris` at the end.
5. **Extract:** from the edit folder, `python ../../edit/extract.py` cuts all clips in parallel (about 100 s for 22 clips). It tracks faces, converts any source to 60 fps, applies each shot's grade once, and stores 4:4:4 JPEG frames. Check `out/sheets/clips.jpg`, and read the WARNING lines, which flag a clip that runs out of usable frames (it would freeze). After changing one shot's `src`, framing or grade, re-extract only that shot: `python ../../edit/extract.py 7`. A WARNING usually means the catalog merged two source shots, so move the in-point past the cut or pick another shot.
6. **Draft:** `python ../../edit/render.py video --draft` makes a 30 fps review copy in about 45 s. Check transitions in detail with `python ../../edit/render.py sheet NAME t0 t1 0.05 10`: look for matte edges, flat-looking graphics, and shots that are too dark or too bright.
7. **Final:** `python ../../edit/render.py video [--out NAME.mp4]` renders straight into the encoder (x264 medium, film tuning, crf 18) with the soundtrack in one pass, giving `out/edit.mp4` in about 2.5 min. `bash edit/build.sh edits/<name>` runs extract plus final in one step from the repo root, and adding `--draft` gives the quick version.
8. **QA:**
   - Re-measure the cuts against the grid; every hard cut should be within ±20 ms.
   - Look at a 4 fps overview sheet of the encoded file.
   - Check the last frame flows into the first.
   - Check the loop seam: the difference between the last and first frame should be close to a normal frame step.
   - Check the file size (about 75–90 MB for 19–22 s).
9. Deliver the MP4 and list anything unverified. You cannot listen to the mix, so say that the SFX level should be checked by ear.

To add a new transition: write `t_<name>` in `timeline.py`, register it in `TRANSITIONS` with its window relative to the cut, add its sound in `audio.py` `sfx_for`, and add a `SHIFT` in `timing.py` if it should land late.

## Known limits to tell the user about

- 720p scene packs get upscaled about 2.7× in the 9:16 crop and look soft. Ask for a 1080p or 4K pack when quality matters.
- The graphics (fronds, smoke, blood, water) are procedural approximations of After Effects-style assets. The leaf wipe and blood spatter are the most stylized.

- Most packs repeat about 60% of frames (24 fps material in a 60 fps file). `--sr` reuses one upscale per unique source frame.
- Packs at 30 or 24 fps are converted to 60 fps by repeating frames, so playback speed is right but slow motion looks steppy. Prefer 60 fps packs for slow, flowing shots.

## When the user gives feedback

Update this file so the preference sticks. Change the rule and add a dated line to the log below. If a change only applies to one edit, put it in that edit's config instead.

### Preference log
- 2026-12-21: Phantom v4 feedback: dislikes the surgeon lines and the camera focus brackets; wants still more graphics and transitions. No drawn lines or viewfinder graphics over his face; use light, shadow and physical objects instead. No transition repeated within an edit.
- 2026-12-21: Phantom v3 feedback: "substantially better than the first version". Asked for more graphics and transitions, graphics that set the transitions up, cool camera pans and movement, sharper clips, a new opening scene and a more detailed loop.
- 2026-12-21: Phantom v2 feedback: "kind of like" it, but too many unique transitions and it strays from the Dexter feel; wants cohesive, cinematic, loop included. For Dexter, stay inside ONE visual language (blood, steel, plastic, lamplight, evidence), repeat motifs, use clean cuts between set-pieces; no digital or novelty effects (halftone, tiles, datamosh, thermal, drum, vortex, liquid metal). This limits the density rule logged for v1.
- 2026-12-21: Dexter x Phantom v1 feedback: "remake the edit but with more transitions and graphics and just better overall", and add sound effects. Dexter edits on a hard beat want the Remedy density: a different graphic on every cut, graphics on the drum hits, audible sound effects.
- 2026-11-16: "This edit is adequate, make it a standard": The Flash × Remedy v7 is the speedster standard (`--from remedy`), replacing Still Friends. Its arc of feedback: v1 too sparse -> animate every hit; repeats -> every transition once; polish -> measured smoothing pass; the 0:17 prism -> a real-emblem trace with lightning; a hero lightning strike on the loop.
- 2026-11-16: Remedy v5: the user asked for the 0:17 prism to become an emblem transition that traces his actual emblem with lightning, smooth and cinematic (`emblemtrace`). Lessons: track the real emblem with a fitted smooth path (per-frame detection jitters); check the source for camera cuts the scene detector misses (a cut to a closer angle mid-shot broke the lock).
- 2026-11-16: Remedy v3 feedback: "still room for improvement... smooth out transitions, animations". Method that worked for a polish pass: measure every frame-to-frame difference and brightness jump in the render, then even out the outliers (exposure-match strobe frames, keep cut flashes at ~0.10 added light, no white blooms), and make dives one eased (smootherstep) camera move that lands on the beat.
- 2026-11-15: Remedy v2 feedback: "diversify the transitions and make them different instead of the same. I do like the improvements you made." Rule: every transition in an edit is used once (glue included); keep the beat overlays.
- 2026-11-15: Remedy v1 feedback: "drastically improve... significantly more animations, transitions... keep up with the beat... be creative with the graphics but don't be outlandish"; the flat monitor-wall loop was "underwhelming". Rule: on a beat-driven drop, animate every kick/snare (slabs, emblem pulses), give silent steps their own move, leave no plain cuts, and make the loop the biggest moment.
- 2026-11-15: **The user made Still Friends v8 the speedster / superpower standard** ("This edit is adequate, make it a standard"). `new_edit.py --from still_friends`. Treat it as the minimum to beat.
- 2026-11-15: Still Friends v7 feedback: "the aforementioned problems are still present" (opening, 0:10, loop). v8 took a different approach for all three -- cinematic camera techniques instead of overlaid graphics: `zoomthru` (a zoom-through that carries one camera move across the cut), `speedramp` (slow-mo into a fast ramp and whip), `memtunnel` (a 3-D flight down a corridor of memories, given more time). Lesson: when several polish rounds don't land, change the technique, not the parameters.
- 2026-11-15: Still Friends v6 feedback: the 0:10 transition (red match) "very subpar"; loop needs to be better animated and more visually appealing; the opening more seamless and improved. v7: `speedpass`, `memories5`, `emblemflare`. Lessons from previews: avoid jagged per-point jitter for lightning (use `bolt_path`), soften every mask edge that moves (hard wake edges read as seams), keep flares tight on already-bright footage.
- 2026-11-15: Still Friends v5 feedback: the drop emblem must be **the emblem attached to Barry** (the real one in the footage), seamless and high quality; the 0:10 warp replaced; the newspaper should match **the show's future newspaper** and pan to the byline ("Iris West-Allen"), cinematic; replace the 17 s animation; loop more cinematic and better animated; "the best flash edit you have made." v6: `emblempull`, `redmatch`, `futurepaper`, `boltiris`, `memories3d`. Echoes the 2026-11-10 lesson: anchor Flash effects to the real emblem in the footage.
- 2026-11-15: Still Friends v4 feedback: replace the beginning transition with a Flash-themed, well-designed animated one; the "dust away" (`disperse`) at 0:10 replaced with a more cinematic shot and transition; the 14 s transition replaced, preferably **a graphic into a transition**; and the loop should be **more unique and creative, like the Dexter loops** (slidebox, vinyl, shades). v5: `emblemmatch`, the fireball-run shot + `warp`, `flashpaper`, `memories`. Loops: an object/world that holds the whole edit (slides, panels, a record) beats a camera move.
- 2026-11-15: Still Friends v3 feedback: disliked the blue lightning (`crackle_blue`) over Barry at the beginning, the glowing-eyes shot and the transition before it (`remnants`); wanted the loop drastically improved and **seamless**. v4: arcs removed, shot and transition replaced (`phaseslice`), `whiploop` (a continuous speed-out whip pan with no flash or cut at the seam). Seamless loops = one continuous camera move that eases into frame 1, not a reveal effect.
- 2026-11-15: **The user: "from now on do not do solo revision rounds."** Deliver v1 and wait for the user's feedback; don't run a self-directed revision pass (v2 of your own accord) unless asked. (Per-transition previews and QA fixes before the first delivery are still part of building it.) Still Friends v2 feedback: remove all the primary transitions (accel, tornado, flashtime, ringpop, breach loop) and replace them with better thought-out, better animated transitions and graphics.
- 2026-11-15: The Flash × "ARE WE STILL FRIENDS?" (Tyler, the Creator; `edits/still_friends`). The user asked for a brilliant, visually appealing Flash edit with custom transitions/animations/graphics that serve the flow, **then a self-run revision round** (fix or replace weak transitions and dead space). Section: the bridge's near-silence into the final chorus, 2:33.633-2:52.910 (the drop on step 6). Kit VII. Revision round (v1 -> v2): lifted two near-black shot openings; removed `echo` from the Flash Time shot (it double-exposed the freeze) and strengthened its streak and freeze; reduced the tornado's twist so both shots read inside the vortex; filled dead holds with `crackle_blue` (hush), `dust` (dark masked hold) and `ripple` (pre-loop hold). Rejected in revision: gold `crackle` on a hold (the loose wandering arcs the user disliked before).
- 2026-11-14: **The user made Perfect Girl v11 the Dexter standard** ("This edit is adequate make it a standard"). `new_edit.py` defaults to `perfect_girl`. Treat it as the minimum to beat.
- 2026-11-14: Perfect Girl v10 feedback: replace the glove with a better animated, more visually appealing, **emphasised** counterpart. v11: `carve`. The user approves of physical, crafted Dexter objects (knife, slide, notebook) far more than abstract or anatomical effects (iris, latex).
- 2026-11-14: Perfect Girl v9 feedback: the user didn't like the eye dive; wanted a cooler Dexter-themed transition never used before. v10: `glove` (a gloved hand pushes through the screen like latex, then tears it open).
- 2026-11-14: Perfect Girl v8: the user asked for one more focal-point transition, very cinematic, well animated and visually pleasing. v9: `eyedive` replaces the whip at 0:14.9 (sunset close-up -> street smile).
- 2026-11-14: Perfect Girl v7 feedback: remove the subtitle text ("TONIGHT'S THE NIGHT.") and the light-trails animation at 0:09. v8: both removed; 0:09 is a clean hard cut. Lyric/narration text is now unwanted in this edit.
- 2026-11-14: Perfect Girl v6 feedback: remove the case info (the slide label) on the trophy; replace the ~0:08 transition (the film strip) with one more Dexter-related transition; other improvements welcome. v7: `codepage` (Harry's Code on the back of a turning notebook page), slide label removed, light trails clear the face sooner.
- 2026-11-14: Perfect Girl v5 feedback: remove and replace all the blood spatter; instead **one really cool, unique, well-thought Dexter transition involving blood**, plus new creative transitions elsewhere. v6: `trophy` (scalpel nick, bead of blood as a lens, dive, slide press: his trophy ritual), `filmstrip`, `lighttrails`, `panes`. Takeaway: blood works best as **one crafted ritual moment**, not repeated spatter.
- 2026-11-14: Perfect Girl v4 feedback: remove the end narration ("AND IT'S GOING TO HAPPEN AGAIN AND AGAIN"), the sink drain and the white tee; replace them and the 0:03 drop transition (neon trace) with **blatantly obvious Dexter elements: blood spatter, blood drops, cinematic**; add more transitions, animations and graphics. v5: `lensdrop`, `castoff`, `bleed`, `splatburst` (replaces a cut), `drip` fx. Takeaway: for Dexter, **blood is the clearest signature**: literal, glossy, physical blood (drops, spatter, cast-off, runs) beats subtle references (credits rituals) the viewer may not recognise.
- 2026-11-14: Perfect Girl v3 feedback: "still the same transition at 8 seconds" (it was the car window at 7.0-7.8 s, never replaced: when the user names a time, check which transition window actually covers it, and say which one you're changing); the edit felt lackluster and **not Dexter enough**: wanted more cinematic elements and animations tailored to Dexter's niche. v4: `tee` and `drain` (opening-credits rituals), cinematic letterbox, his pilot narration as subtitles ("TONIGHT'S THE NIGHT." / "AND IT'S GOING TO HAPPEN AGAIN AND AGAIN." into the loop), a red Dark Passenger double. Takeaway: a theme like "Miami night drive" is not enough on its own; **every Dexter edit needs Dexter's own iconography** (credits rituals, kill room, slides, narration, the Dark Passenger).
- 2026-11-14: Perfect Girl v2 feedback: the sun window and the 0:08 mirror were "still subpar" (scrap them, different animations), the split-flap at 0:11 "lackluster" (want more creative, visually appealing, better animated); the user **liked the sunglasses loop** and asked for it more seamless and cinematic. v3: `neontrace` (drop), `rackfocus` (0:08), `tear` (crash); loop smoothed (tracked lens path, push-in, radial blur, early landing). Takeaway: prefer transitions that work with the footage itself (its outlines, its focus, the print it's on, a real object in it) over graphics pasted on top.
- 2026-11-14: Perfect Girl v1 feedback: the outrun sun "doesn't do anything inside of it" (a graphic must carry the transition: now the sun is a window onto the next shot that fills the frame); disliked the 0:08 transition (streetlights) and the water-drops wiper at 0:11; remove the mirror text, polish the mirror, and don't use it as the loop -- make a more creative, visually appealing loop. v2: `sunwindow`, `mirror2` mid-edit, `flaps` on the crash, `shades` loop (dive into the first shot reflected in his sunglasses). Lesson: **every graphic must do the transition's work (hold or reveal the next shot), not just decorate the cut.**
- 2026-11-14: Dexter × "The Perfect Girl" (Mareux, `edits/perfect_girl`). Brief: the best Dexter edit yet, **no AI upscaling**, creative graphics, animations and transitions **but not overbearing: graphics shouldn't be lame or too elaborate**, made efficiently and with quality. Answer: kit VI "Miami Night Drive", six restrained cinematic graphics (palm pass, outrun horizon on the drop, car window, streetlights, rain and wiper on the crash, rear-view mirror loop), 12 shots at a gliding pace, neon-noir grade, no lyric text (the song is effectively instrumental; Whisper hallucinates on it). Tempo note: `sections.py` reported 64.5 BPM for a 129 BPM half-time track; its grid step (0.465 s) is a real beat, which suits slow, smooth cutting. Section: the no-hats build into the second groove, 1:49.931-2:08.536 (5 tool bars), drop on step 8 and crash on step 24. Preview lessons: a foreground pass must not black out the frame (use a narrower object that wipes); a wide mirror must not tile the inner image (one sharp image plus a blurred reflection).
- 2026-11-12: **The user approved X Gon' v3 and made it the Dexter standard** ("I like this edit make it a standard"). `new_edit.py` now defaults to `x_gon`.
- 2026-11-12: Dexter × "fragment" (slowed) (`edits/fragment`), the user asked for the best Dexter edit yet with many new graphics, animations and transitions and my own twist. Twist: "The Kill Ritual" (Kit V). Section: the riser bar with the song's only vocal ("I'm gonna kill you!", typed on screen) into the second drop, 0:39.159-0:58.741, 98 BPM; the 808 drop lands a half-beat early (#7), so cuts sit on the odd half-beats. Cold night grade, red heartbeat pulses. Preview lessons: graphics must read at a glance (the first saw was a grey blur until it got crisp teeth and a fixed sheen; the first fingerprint was concentric rings; the cleaver looked like a framed photo until the reflection was kept faint until the dive).
- 2026-11-12: Dexter × "X Gon' Give It To Ya" (DMX, `edits/x_gon`). v1 (verse section 1:28.1–1:48.3, New Person's kit reused) was rejected: **"reuses too many of the same transitions from the previous edit"**; the user asked for my own twist and new style, more tailored to the song, with new animations, graphics and transitions. v2: moved to the hook (1:07.878–1:28.088, 8 bars at 95 BPM, two identical 4-bar phrases), all-new Kit IV acting out the words (ROCK punch, ROLL tape/roll-up, POP mugshot/bulb, X knife/spray, cuffs, luminol, vinyl loop), lyric hits, grittier grade (con 1.2, sat ×0.85), zoom bumps on kicks and colour hits on the punch shots. `sections.py` picks the outro here (3:11.7); choose the hook by hand.
- 2026-11-12: X Gon' v2 feedback: the loop's start didn't read as a record (fixed: fast pull-back, tilted turntable view, stronger vinyl sheen, spindle); the user disliked the light-breaking (bulb) animation (replaced with `target`); "smooth and polish the edit". Polish for v3: motion blur in every transition (`MBLUR = True`, two sub-frames, 180-degree shutter), soft zoom bumps only on the strongest kicks (`BUMP`, `BUMP_KICKS`, `BUMP_DECAY`), no snare colour-split hits, lyric text fades out instead of cutting. Treat these as the default polish for future edits.
- 2026-11-12: **The user made New Person, Same Old Mistakes v6 the Dexter standard, and likes all its transitions** (badge, tape, newspaper, evidence bag, blinds, plastic, crown, red flash, knife, case file, slide-box loop). `new_edit.py` defaults to it.
- 2026-11-12: New Person v5. Opener `photo` replaced with `badge`; red stamps and evidence markers removed ("clunky" counters); the VHS rewind loop wasn't creative enough, so it was replaced with `slidebox`. Loops should be visually rich, thematic graphics, not just an effect.
- 2026-11-12: New Person v4. The user disliked the strings opener and the blood-in-water transition, and **loved the evidence-bag graphic**: physical, labelled forensic objects are the direction. They asked to fill the dead space with animations and graphics. Added `photo`, `casefile`, `stamp:`, `markers` and `idbox`. Every hold now carries a graphic.
- 2026-11-12: New Person v3. The user disliked the kaleidoscope opener and found most of the other transitions lackluster. They want **every transition to be unique and tied to a custom drawn graphic**. Replaced kaleido, rorschach, drops and a blur with `strings`, `bag`, `crown` and `bloodwater`. Treat plain blur, whip and dip as glue only, and keep them rare.
- 2026-11-12: Feedback on New Person v1. **No shots that read as still pictures; every shot must visibly move** (a head turn, an action, a camera move), so pick shots with `tools/motion.py` (optical flow; aim for motion >= 0.6, the top half of a pack). **Faces must be framed on point**, so use `frame='auto'` (extract.py sizes the crop so the face is about 30% of the height with the eyes in the upper third, and follows the face vertically too). The mirror-doors transition is rejected; `blinds` replaces it. The blood-drop `iris` loop felt lame here; `rewind` replaced it. Prefer loops that mean something for the song.
- 2026-11-12: Dexter × New Person, Same Old Mistakes (`edits/new_person`): the user asked for the best Dexter edit yet, with stunning unique transitions, no AI upscaling (1080p clips preferred; none exist, so 720p with plain resizing) and an efficient build. Final `dexter_new_person_edit_v1.mp4`: 18.95 s at 60 fps, 74.5 MB, built in about 1 hour with no upscaling pass.
- 2026-11-11: The user asked for the best Flash edit yet, with custom graphics and animations, set to Mr. Blue Sky. Built `edits/blue_sky` (final `flash_blue_sky_edit_v1.mp4`: 21.65 s at 60 fps, 84.8 MB, hard cuts 4–14 ms from the beat, no frozen or black frames): a bright sunny grade (sat .78) instead of the muted speedster look, ML-upscaled footage, and the blue-sky kit above.
- 2026-11-10: The user asked for the best Dexter edit yet, "above and beyond", with multiple custom effects, animations, graphics and transitions, using voidfx references and The Less I Know The Better. Built `edits/less_i_know` (see "Flagship candidate"). It is the first edit with lyric typography, a black-and-white selective-red grade, and ML upscaling.
- 2026-11-10: **The user made Flash × Slaughter House v3 the standard for speedster / powered-character edits**, while noting it is still not at the quality they're pursuing (see "Second standard"). `new_edit.py --from flash` scaffolds from it.
- 2026-11-10: Flash edit v3. The user disliked the gold light sweep over Barry's face on the final hold (removed everywhere; `ripple` replaces it) and the bolt left in the middle after `strike` (a bug: it now burns out within about 0.1 s and the torn edges fade). They then asked for the emblem to be **drawn as a high-quality animated graphic** instead of tracking the real one, which led to `draw_emblem` and the new `emblem`. Takeaway: for character symbols, the user prefers a crafted, well-animated graphic (draw-on, pop-in, strike, glint, dive) over effects pasted onto footage. QA now scans every frame for invalid pixels (NaN shows as a black frame).
- 2026-11-10: Flash edit revision (v2). The user liked the transitions' structure but not how the animations looked. Changes: the emblem transition must use the **real emblem in the footage**, with the effect drawn on it and the transition coming out of it (not a drawn graphic); the Speed Force tunnel and the wandering arcs on the last hold were too loose (replaced with `boltsplit`); the eye lightning was too much (now a subtle gleam). The user asked for animation wherever there is dead space, which led to bump, rgbhit, echo, sweep and crisper lightning. General preference: **anchor effects to real objects in the shot, keep them tight and crisp, and fill holds with motion tied to the beat.**
- 2026-11-10: Third edit, The Flash × "SLAUGHTER HOUSE" (`edits/flash`). The user asked for the standard's style with the edit's own Flash flair (lightning, emblem, eyes), using elements of a reference edit (`media/references/flash_wonderwall_ref.mp4`, user-supplied, not in the Drive manifest) without copying it. The kit above was added. Choices: section = first drop + its riser bar (the riser launches the loop back into the drop), rather than the last chorus; no lyric captions, although the reference had them (the style excludes text). Footage is from all seven Flash packs; median sharpness 663, faces 41% of frame height (lower than the standard on purpose: speed and lightning shots).
- 2026-11-10: **The user approved Dexter × Hold On v3 and made it the standard for future edits** (see The standard above; `tools/new_edit.py` scaffolds from it).
- 2026-11-09: Style adopted as the default for all future edits, based on the Dexter × Doomsday voidfx reference (first build: `edit/`, `dexter_doomsday_edit_v1.mp4`).
- 2026-11-10: The user rejected the glass `shatter` too and asked for a creative transition themed to the character (not blood, not forensic), such as a shape that selects an object and pans into it. It was replaced with `knife`, and the user generally likes the edit's quality. For new edits, prefer character-signature objects used as shape windows or masks.
- 2026-11-10: Feedback on the Hold On edit: the user disliked the glass light-streak glow, the floating slide graphics with the slide wipe, and the water rise, and asked for new, unique animated transitions instead. They were replaced with `shatter`, `scope` and `plastic`. The user also rejected the dark extreme close-up (teeth) after the smoke, which was replaced with the blood-room look-up shot. Prefer fresh, physical, themed animations over overlays that just glow or tint.
- 2026-11-10: Second edit, Dexter × "Hold On, We're Going Home" (`edits/hold_on/`). It established that a section is a final chorus of exactly 8 bars that loops on its downbeat, that big transitions go on the measured loudest hits, that shots are chosen by sharpness and face size (sharper sources than the first edit), and added the `confetti` transition.
- 2026-11-09: Faster pipeline. The plan lives in config.py alone, with cuts, transitions and SFX derived from it. The grade is applied once at extract time, the draft mode takes 45 s, and render plus encode is a single pass with no intermediate image files.
