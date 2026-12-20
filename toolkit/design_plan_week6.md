# Week 6 design plan (21-26 Dec 2026)

## Data
- Week 5: all 12 posts published. Facebook reel 132 plays (51 and 25 before): the reel is the strongest format. Instagram reel 10 views, 67% skipped early, so the first frame has to tell the story without sound. Single images 4-8 IG views, carousel 4. 3 followers on IG and FB. Samples are tiny; treat as hints.
- Times (Metricool): IG/FB 10:00 strongest on weekdays, 18:00 next; LinkedIn 11:00 every day. Saturday weakest on IG.
- frontend-design skill was not available in this session; the artifact design guide was used in its place. Canva: still no AMDB brand kit.

## Topics
1. Mon 21, image: search your own name the way a patient does (online presence, quick self-check).
2. Wed 23, reel: the empty chair at 10:30. A reminder message the day before: day and time, map location, one question (confirm or postpone).
3. Fri 25, carousel (Hack list): January's posts in three folders: Answer, Show, Invite. Slide 5 shows the four weeks filled in.
4. Sat 26, image: the website as a door that stays open (a service not shown since week 1).

## What changes vs week 5
Weeks 1-5 were drawn in CSS/SVG. This week every hero is a modelled and lit 3D scene (Blender Cycles, toolkit/blender6): real refraction, real soft shadows, real materials.
- P1 (light): a loupe over a printed search page. The glass really magnifies the line "Last post: 8 months ago".
- P3 reel: a waiting room seen front-on, one empty chair, a clock at 10:30 whose second hand moves from frame 1. Light comes back on the chair when the patient answers.
- P2 (flat lay): three paper folders, seen from above; each interior slide opens one folder with its own prop.
- P4 (dark): a clinic doorway at night, light falling on the steps.
- Headlines in one colour (no italic cyan phrase), bigger, fewer elements per canvas. No 01/02/03 numerals.

## Self-critique checklist
Orphan Arabic word, text on busy texture, light direction consistent, objects cropped on purpose, contrast, footer clear.

## How it was made (for next weeks)
- pip install bpy, then toolkit/blender6: bl.py (helpers), s1 loupe, s2 folders (top-down orthographic, 100 px per unit, so HTML text lands exactly), s3 waiting room, s4 doorway. A full-size render takes 1-5 min on 2 cores: test at 40% and 24 samples first.
- Renders are the background of week6.py; text stays in HTML so Arabic shapes correctly.
- Voice: ElevenLabs via Speko still refused (needs a $5 top-up); munsit Hassan used. Transcribed with two engines, twice each: every word correct; the engine that kept the brand name heard it correctly.
