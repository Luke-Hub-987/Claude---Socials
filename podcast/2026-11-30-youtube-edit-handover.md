---
type: handover (Luke records and uploads; Claude edits the YouTube version end to end)
episode: "Magic episode 01" in Riverside (30:53), the Art O'Neill episode
youtube_title: I'm Not Fit Enough for This 62K Night Race
---

# YouTube edit: what Luke does, what Claude does

## Luke (about 15 minutes)
**1. Phone intro (30 seconds, just Luke):** phone horizontal, 1080p, 30 fps, HDR off (iPhone: Settings > Camera > Formats > Most Compatible). Eye level, facing a window, the clip-on mic plugged in, the same clothes as the podcast. Two seconds of silence before and after. Three takes, untrimmed. Script (humanizer: 0 flags, 78 words):

"In 1592 a prisoner escaped Dublin Castle down the toilet chute, but he died in the snow before he reached Glenmalure."

"On 15 January I'm running his route through the night, 62K over the mountains, but I've bet I'll finish top 10 in my class and I'm not fit enough yet."

"Last year 10th in my class was still in the dark at 5:20 in the morning, so here's the podcast on how I'm going to get there."

**2. Riverside export:** open the full episode (30:53), not a clip. Captions > Remove captions. Leave the pauses in. Keep the 16:9 side-by-side layout. Export > Video > 1080p, MP4. Then ... above the transcript > Download subtitles (SRT).

**3. Google Drive** (the Google account connected to Claude): a folder named `Dead Legs YouTube EP1` holding `episode.mp4`, `episode.srt`, `intro-1`, `intro-2`, `intro-3`, a `photos` folder (only photos you own or have permission for) and the thumbnail photo (head torch, at night). Then right-click the folder > Share > General access: **Anyone with the link, Viewer** > Copy link, and paste the link to Claude (the Drive connector can't pull a 1 GB video into the chat; a link download works from here, checked 30 Nov). Turn the link off again after Claude says it has the files.

## Claude
Tools ready here (30 Nov): ffmpeg, auto-editor (silence cuts), gdown (Drive link downloads), Playwright and the card templates. Free-licence images are pulled directly (Pexels licence, or Wikimedia Commons with the credit in the description); no keys or repos needed.

Silences tightened; the intro, then the episode; the four cards at the right moments (`motion/dead-legs/aon/`) plus any new ones the transcript calls for; free-licence images (Pexels/Unsplash licence) only where they add something; chapters from the subtitles; 2 thumbnails for Test & Compare; title, description (line one the race-plan offer and link, then chapters) and pinned comment. Everything goes back into the same Drive folder.
