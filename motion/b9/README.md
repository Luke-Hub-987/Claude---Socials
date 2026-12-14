# Batch of 9 (Luke, 14 Dec): Diagrams-of-Thought top zone + tight cuts

- `diagrams.py <dir>` writes the 9 schematic panels as HTML; `node shoot.js <dir>` renders them at 2x (paper #F2EFE9, #111 3px ink, black stamps, JetBrains Mono, serif figure captions; style references pulled from Are.na `diagrams-of-thought`).
- `build9.py <v01..v09> <work>`: work holds `raw/` (Drive files), `txm/` (faster-whisper medium.en word timestamps), `dg/`, `ph/`. Config `videos9.json` (parts, retake `drop_ranges`, caption `phrases` fixes, OST, top layout). `PLAN_ONLY=1` prints the cut length only.
- Cuts: speech = energy >= clip noise floor + 11 dB within 0.15 s of a Whisper word; every gap >= 0.18 s down to 70 ms; 30 ms lead-in, 100 ms tail; frame-grid cut points, 15 ms equal-power-free linear crossfades with no drift; 85 Hz high-pass, 2.5:1 compression, two-pass loudnorm -14 LUFS / -1 dBTP.
- `qa9.py`: durations and a frame strip.

Raw file -> video (matched by the spoken opening): 1teFJz Intro A + 1wHP4r shared body = 01; 1JWOCg Intro B + 1wHP4r = 02; 1IuGpi = 03; 1k4jzw = 04; 15cRoq = 05; 1aXmDA = 06; 1k93ot = 07; 15uLcw = 08; 1A7Ywz = 09.

Photos (license before posting; graded +18% contrast, -20% saturation, 2.5% grain):
- 01 rugby-mud.jpg: Irish Times, irishtimes.com/sport/gamely-battling-the-elements-1.1239235
- 02 gaa-floodlit.jpg: Irish News, irishnews.com/gaa/gaelic-football/neil-loughran-why-friday-night-lights-debate-is-worth-a-serious-look-3IYBVRAZS5B2TEBFJMTFISDGZY/ (Gaelic football under lights)
- 03 squat.jpg: Tom's Guide, tomsguide.com/wellness/fitness/im-a-personal-trainer-5-things-i-wish-id-known-before-trying-barbell-squats-for-the-first-time
- 06 bagels.jpg: Pexels 28056731 (free licence)
- 09 marathon-start.jpg: runabc.co.uk/manchester-marathon-race-report-2024 (Manchester start)
Are.na sport boards were searched first (sports-photography, marathon, rugby, bagel channels): nothing topic-specific, so the photos above. Wikimedia Commons returned 429 (rate limit) on every query.
