# Reel edit: STOP JUDGING / YOUR RUN BY THE / FIRST 10 MINS (30 Nov)

Source: Luke's take from Drive (one 82 s vertical take, HEVC 1080x1920). Final: 71.6 s, 1080x1920, H.264, -14 LUFS.
- Pauses tightened (ffmpeg silencedetect -32 dB, cuts of 0.25 s+ with 0.07 s kept each side, 40 segments; "Have a good one" cut), alternating 1.00/1.07 punch-in after each sentence pause to hide jump cuts (`build.py`, `pass1.txt`).
- Overlays (`page.html` -> PNGs): frame one = white top band title, STOP red, title only for 3 s (no captions before 3.0 s); stage markers with a STAGE N OF 3 tag and a progress bar; the pace card for 5.5 s from the save line and again from the sub-4 6:30-6:35 line; the rehook band; the send band (`pass2.txt`).
- Captions: Whisper small.en word timings, corrected to the script (Whisper heard "oxygen" as "auction"), 3-word chunks, Anton 138, chest height, numbers / OXYGEN / SUB-4 in yellow (`caps.ass`).
- Delivery: the Drive connector takes 10 MB per upload and 4.2 MB per call, so the 37 MB final was sent in chat; Drive got the cover and the caption text. For the next edit: send video files through the chat, or Luke shares a Drive folder he can drop files into himself.
