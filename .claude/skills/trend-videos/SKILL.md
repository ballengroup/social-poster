---
name: trend-videos
description: Lori's trend videos. Find real TikTok/Reels trends (formats many creators are copying), rebuild them from her own clips with on-screen text and no audio, and save every video she likes to Apple Notes with the caption, the video, the song to add and a thumbnail. Use for "make trend videos", "do another", "3 new ones", "put it in my notes", and the daily trend run.
---

# Trend videos (Lori's clips → trend → Apple Notes)

## How to talk to Lori
- Use her name.
- Keep replies to 2 to 4 short, plain sentences. No bullet points, numbered lists or headers in chat.
- No tech words, and never "folks".
- Give each post caption in chat under a bold "**TikTok, trend:**" label.
- When she says "keep going" or "do another", finish one and start the next without asking.
- Show her the finished video. Don't tell her the plan or list options first.

## One video at a time
On 2026-12-19 Lori said: "stop doing 3 at a time, do 1." Make ONE video per run, the best one you can. Don't send extra versions or options. This replaces her earlier ask for 3 a day.

## TikTok only
On 2026-12-18 Lori said: "we can make it for TikTok and I can share that video to instagram, don't need to make two." Make each video once, for TikTok: a TikTok sound, a TikTok caption, a TikTok-only Metricool draft. She shares it to Instagram herself. Don't make Instagram versions, captions or song notes.

## Work-related only
On 2026-12-19 Lori rejected a batch of cat, lip gloss and empty-nest jokes: "from now on, they must be work related, these get me nowhere." Every video must be about her work:
- TikTok Shop creator who tests beauty products, gift sets, home and kitchen, and cat products
- full-time affiliate marketer and blogger
- working for herself at 55
- coaching people on building an online business and content creation

Cats, Gen X and age humor are fine as the flavor of a work point, never the whole video. The caption points to her work too: her TikTok Shop showcase, or that she coaches people on building an online business.

## 1. Find a REAL trend
A trend is a format or sound that MANY creators are copying right now. One creator's viral post is not a trend, however big it is.
- **Search the roundups.** Run WebSearch (extended) for this week's TikTok/Reels trends and trending sounds, with the date in the query. Use the roundups that come up: YPulse viral list, Later, Ramdam, TIME Marketing, On4t, Tokchart, CreatorDB.
- **Confirm in vidIQ.** Use `vidiq_instagram_tiktok_outlier_search` (concept, last 21 days, audience women 40-65) and/or `vidiq_tiktok_trending_sound_search`. You need several different creators using the format, or a sound with a high videos-per-day count.
- **Skip trends that need things she doesn't have:** lip sync, acting, dancing, a partner, kids or new footage.
- **Same trend twice:** a second joke on the same real trend is fine. Going back to one-off viral posts is not.

## 2. Write the text (her taste)
- **Work first:** the line has to be about her work (see "Work-related only"). If a trend can't carry a work point, skip it.
- **Punchline:** keep the trend's real punchline structure, short and genuinely funny.
- **Short:** about 20 words or less. Long text is hard to read.
- **Make the joke on her:** self-deprecating, never braggy about money, stuff or her life.
- **Facts you may use:**
  - 55, empty nester, Gen X
  - recently moved to Newport Beach by the ocean
  - full-time affiliate marketer and TikTok Shop creator
  - coaches online business and content creation, and blogs
  - has cats
  - travels solo
  - cruises (Alaska, Caribbean)
- **No income or results claims.**
- **Loved:**
  - "dear santa, I'm a size whatever still fits after the cruise buffet btw"
  - "Today I ordered gifts for our maid, our cook & our cat sitter. It's me. I ordered gifts for myself."
- **Hated:**
  - videos with no tie to her work (2026-12-19: a lip gloss joke, a cat joke, an empty-nest lights joke)
  - one-off viral posts, "come with a warning", affirmations
  - a sad "bad day" cat line
  - braggy lines

## 3. Pick the clip
- **Where her clips are:**
  - Google Drive. File names are her captions. Folders: 1nJLT-z6ji8h67bn1K5R83Dt8nqxyLnWq (2025 to spring 2026) and 16olVgrUlrN_ZHtYWbVlnsrbHGezE_usw (fall 2026).
  - On her Mac, also her Photos app: export the originals to a work folder.
  - She can also share clips from her phone's Photos into the Drive folder Daily Trend Videos.
- **The clip must show what the joke says.** Christmas topics get Christmas footage.
- **Never her old house.** On 2026-12-19 she said: "you put me in my old house, i don't live there." For anything set at home (rooms, kitchen, bed, yard, pool, cats at home), use only clips from the fall 2026 folder, filmed after she moved to Newport Beach. Clips from the older folder are fine for travel, cruises and products only.
- **Bright clips only.** Brighten a dim one, or skip it.

## 4. Build the video
- **Format:** 1080x1920, 30 fps, NO audio (she adds the song). Fill the whole screen by cropping. NEVER use black or blurred bars above and below the clip.
- **Sharpness:** scale with lanczos and add a light unsharp. If there's old burned-in text, blur that spot with a soft-edged mask and cover it with the new text.
- **Text design.** On 2026-12-19 she said the text "isn't right, needs to be easier to read." The small plain white text from 2026-12-17 (44-52 px, 25-30 words) was too hard to read. Use this instead:
  - **Few words:** about 20 or less, in 4-5 short lines.
  - **Font and color:** white TikTok Sans weight 700 (`npm pack @fontsource/tiktok-sans`), about 54-60 px on a 1080-wide frame, line spacing about 1.2.
  - **Contrast:** a tight soft dark edge around the letters plus a soft shadow, so it reads on bright clips. Check a frame at phone size before sending.
  - **Still not allowed:** boxes, thick cartoon outlines, all caps, fancy fonts. She called those amateur on 2026-12-16 and 17.
  - **Case and alignment:** sentence case with normal punctuation, centered, each line no wider than about 80% of the screen.
  - **Timing:** all text on screen from the first frame and static the whole time. No line-by-line reveals.
  - **Placement:** in a calm part of the frame, above her head (about 13-33% down), dead center, or lower-middle (ending by about 75% down). Keep it off her face and the cat, out of the bottom quarter, and away from the right-side buttons.
  - **Renderer:** `trend_overlay6.py` (kept next to this skill). Spec: `{"blocks":[{"lines":["...","..."],"top":0.53,"size":58,"weight":700,"gap":1.2}]}`. Run it as `python3 -I trend_overlay6.py <font files folder> spec.json out.png`.
- **Two files:**
  - a Drive copy under 6.5 MB (two-pass at min(6000, 48000/duration) kbps)
  - a high-quality copy for her (crf 16)
- **Thumbnail:** a 1080x1920 JPG cover made from the best frame (her face or the cat clearly visible), with the hook text in her chosen style.

## 5. Deliver
- Upload the Drive copy and the thumbnail to the Drive folder "Daily Trend Videos" (1COsWtnmfCGnnJXOm0T34kPdL_-yD7qQt).
- Send her the high-quality video in chat.
- Then give, in 2 to 4 sentences: the trend, the proof (roundups, creators, views), the song, and where to post. End with the caption under its bold label.

## 6. "Put it in my notes" = APPLE NOTES
"My notes" means Apple Notes on her Mac and iPhone, never a Google Doc. For every video she likes, make one Apple Note, in a folder called "Trend Videos", titled with the trend name. It holds, in this order:
1. **Caption**, ready to paste, with hashtags.
2. **Song to add** on TikTok (exact sound or song and artist, what to search, and the TikTok sound link).
3. **Where to post:** TikTok (@shestarter), and when. She shares it to Instagram herself.
4. **The video:** attach the MP4, and also link the Drive copy.
5. **The thumbnail:** attach the JPG.
6. **The on-screen text**, in case she wants to retype it.

**On her Mac** (Claude Code there), use `osascript`:
- Create the note with an HTML body (`<h1>`, `<b>`, `<br>`).
- Add the files with `make new attachment at end of attachments of theNote with data (POSIX file "/path/video.mp4")`, and the same for the thumbnail JPG.
- If attaching fails, put the thumbnail in the body as an `<img src="data:image/jpeg;base64,...">` and keep the Drive link for the video.
- Then read the note back to check that it's there.

**In a cloud session** (no Mac attached), Apple Notes can't be reached. Tell her that in one sentence and save the note's contents to the Drive folder so the Mac session can add it later. Don't pretend it was added.

**Also make a Metricool draft** for each liked video:
- brand Ballen's Buys, blogId 6979512, time zone America/Los_Angeles
- TikTok only (`providers: [{"network":"tiktok"}]`). The connector can't pick a TikTok song for a video, so she adds the sound in the TikTok or Metricool app.
- Metricool can attach Instagram audio to an auto-published Reel (`instagramData.audioConfiguration`), and it works on her account. Use it only if she asks for an Instagram post: the official hit songs are mostly missing, and they show up only as other users' "original sound" uploads.
- `draft: true`, `autoPublish: false`, with the caption
- TikTok needs `tiktokData.title`
- the media link comes from `vidiq_video_upload` (localFile, then its signed videoUrl)
- set the cover with `videoCoverMilliseconds` or the thumbnail URL

## Rules
- Never post or schedule to any social account unless Lori asks. Drafts are fine for "put it in my notes".
- Never change, move or delete her own Drive files. Only add to the Daily Trend Videos folder.
- Keep one copy of each note. Update a note in place; don't make duplicates.
