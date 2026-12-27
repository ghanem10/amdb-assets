# Week 7 design plan (28 Dec 2026 - 2 Jan 2027)

## Data (Metricool, pulled 27 Dec)
- Week 6 (21-26 Dec) was never approved, so nothing was published after 19 Dec. Its media stays in week6/ for reuse.
- Week 5: Facebook reel 132 plays (best piece so far, again). Instagram reel 10 views, 67% skip, 6.5 s average watch: the first frame must carry the hook without sound. IG images 4-8 views, carousel 4. 3 IG followers.
- Best times for 28 Dec-2 Jan: IG and FB 10:00 every day (Wed-Fri strongest, Sat weakest); LinkedIn 11:00 every day.
- 1 Jan is a public holiday: nothing that day.

## Topics (pillars: patient trust, practical how-to, AMDB service)
1. Mon 28, image (dark): introduce the person who answers the phone. Patients speak to the front desk before they meet the doctor.
2. Tue 29, carousel (light, Hack list): three rules for photographing your clinic with a phone: window light, chest height with the phone upright, clear the counter. Close: consent and keep patients out of frame.
3. Wed 30, reel (dark): pin three posts on Instagram (who you are, your treatments, how to book), so a new visitor sees answers first.
4. Sat 2 Jan, image (light): happy new year to every doctor, clinic team and lab.

## What changes vs week 6
Week 6 moved to Blender renders, but all four posts used one composition: headline top-left, Arabic under it, object below, flat even light. Week 7 keeps the 3D realism and adds camera and light direction, and a different composition per post:
- P1: photographic close-up. A blank staff name badge on a dark desk, sun through blinds striping the desk, shallow depth of field. Headline sits at the bottom (bottom-heavy), the image fills the top two thirds.
- P2: one modelled clinic corner rendered four ways (lamp light / window light, tilted high angle / chest height, cluttered / clear). Each rule slide lays the weak photo behind and the better photo in front like two prints, so the lesson is visible without reading.
- P3 reel: CSS 3D phone with perspective tilt, pins dropping onto three tiles, parallax depth; first frame states the question in big type.
- P4: symmetric, centred. 2027 modelled as thick frosted-glass numerals on a pearl surface with soft morning light and long shadows. EN headline above, AR below at the same weight.
- Grid rhythm: dark, light, dark, light. Labels in sentence case, no "before/after" wording (it reads as patient results in this sector): "Less like this" / "More like this".

## One memorable idea per post
P1 the blank name line on the badge. P2 the same room, better photographed. P3 three pins dropping. P4 glass 2027.

## Self-critique checklist
Orphan Arabic word, text over busy texture, light direction consistent, contrast of small text, footer clear, safe zones in the reel.

## How it was made (for next weeks)
- toolkit/blender7: s1 badge on desk (sun through blind slats; slats hidden from camera), s2 clinic corner with variants ideal / lamp / tilt / clutter, s4 glass 2027. Full renders: 1000x1250 at 96 spp is about 9 min each on 2 cores; never run two renders at once.
- Blender cannot read woff2 and Cormorant's default digits are old-style. Convert with fontTools (pip brotli) and copy the lnum glyphs into the cmap (corm600_lnum.ttf) for lining 2027.
- Voice: ElevenLabs via Speko still refused (needs a $5 top-up); munsit Hassan used, 1.08x tempo. Transcribed twice (gemini, word timestamps): every word matched except "ميد" heard as "ميت" before "ديجيتال"; the spectrogram shows voicing through the closure.
- Reel: CSS 3D phone (perspective + rotateX/Y), pins drop with back-out easing. Keep cards inside x < 850 (Instagram buttons).
