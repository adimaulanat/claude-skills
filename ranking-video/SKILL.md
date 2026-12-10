---
name: ranking-video
description: Build a 9:16 ranking or top-N short from a set of clips and a ranking list, then write its caption and thumbnails, and back up the files to Drive. Works for any topic.
---

# Ranking video

Turns a set of clips plus a ranking list (rank, item, why it ranks there) into one vertical ranking short, a caption, thumbnail options, and an optional Drive backup. Works for any topic: satisfying clips, gadgets, food, places, games. Default language is casual Indonesian unless the user says otherwise. Skip any project rules the user waives.

## Inputs to confirm
- The clips and the ranking list. Match each clip to its rank by looking at the frames, not the file names.
- Platform (default Facebook Pro Reels), language, and whether the clips are AI-generated.
- Ask no more than this. Pick defaults and state them.

## Step 1: inspect the clips
1. `ffprobe` each clip: size, fps, duration, audio stream present.
2. Make a contact sheet per clip at 2 fps with a timestamp on each tile (`fps=2,scale=216:-1,drawtext=text='%{pts\:hms}',tile=5x4`) and read it. Note where the key moment happens, in seconds (the reveal, the result, the punchline).
3. Measure loudness with `ffmpeg -af ebur128=framelog=quiet -f null -` and read the `I:` value. Clips from different sources often differ by 30 dB or more.

## Step 2: research the template (when the user gives a link)
Open the link with Claude in Chrome (follow its skill: load tools in one ToolSearch, tabs_context first, new tab, close tabs when done). If the link is YouTube Studio Research, search the topic plus "ranking", zoom into thumbnails, then open a top result and step through it at the start, middle and end with `javascript_tool` (`video.currentTime`) and screenshots.
Record the pattern, not the content: title wording, colours, where the numbers sit, when each label appears, total length. Never copy footage, wording, or branding.
Pattern seen on top ranking shorts (checked 9 Dec 2026, about 25 s): two-colour title on a black bar at the top, numbers 1 to N stacked on the left over the footage, labels filled in as each item plays.

## Step 3: build the video (Python + Pillow + ffmpeg)
Output 1080x1920, 30 fps, H.264 yuv420p, AAC 192k, `+faststart`. Work in a scratch dir, never in the user's folders.
- **Order:** play #N first and #1 last. Each item gets 2 to 3.5 s of its best part; the last item gets the most time (about 5 s).
- **Segments:** cut each clip into 1 to 2 segments around the key moment from step 1. Add a 0.2 s `tpad` clone so no cut ends on a half frame.
- **Overlay:** one transparent 1080x1920 PNG per item. Top 360 px is a solid black bar with the title in two lines, words alternating white, yellow `#FFE226` and blue `#2EA8FF`. Numbers 1 to N sit on the left at y = 560 + (rank-1) x 135, coloured yellow, blue, red `#FF3B30`, then white, with a black stroke. A label and a small colour emoji appear beside a number only after its item has played, so #N fills first and #1 last. Fonts: Poppins ExtraBold or Bold.
- **Emoji:** render from `NotoColorEmoji.ttf` at size 109 with `embedded_color=True`, crop, then resize.
- **Fit:** `scale=1080:1920`, pad 180 px on top, crop back to 1920 so footage sits under the bar. Adjust the layout if the footage is not 9:16.
- **Audio:** normalise each clip toward -18 LUFS, gain clamped to -6..+28 dB, then `alimiter=limit=0.85`, 30 ms fade in, 50 ms fade out, `apad` and `atrim` to the segment length so audio never drifts. Tell the user which clips needed a big boost, since they may sound hissy.
- **Concat:** encode segments to intermediate MKV (`crf 16`, PCM audio), join with the concat demuxer, final encode `crf 18 -preset slow`.
- Keep the build as one script with a data table of (rank, clip, label, emoji, segments), so a change is a data edit.

## Step 4: verify before sending
Make a 1 fps contact sheet of the final video and read it, then read one full-size late frame. Check: title readable, numbers not covered, each label appears at the right time, the last frame shows all labels, duration and audio are present. Fix and rebuild if anything is off. Send with SendUserFile and, if the user has a connected folder, commit a copy to `videos/<slug>/`.

## Step 5: caption
Write in the user's language, casual tone. The first line carries the search words and a question, for example "Cara membersihkan nat kotor, lumut, dan karat dalam 6 klip satisfying. Kamu paling suka nomor berapa?"
- Add keywords people actually search for the topic, plus the item names. Do not claim search volume unless it was checked.
- Then the ranked list in plain lines without emoji, then 3 to 5 specific hashtags.
- Give two versions: full (shows the order) and short (hides #1 to keep people watching). Recommend one.
- Run the draft through the no-ai-slop skill: no em dashes, no colon reveals, no emoji bullets, no recap line.
- Do not name the AI tool that made the clips (user preference). Still remind the user to switch on the platform's AI label when the clips look realistic.
- Use audio-led hashtags (for example ASMR) only if the sound is good.
- Captions generated from speech will be empty when nobody talks; the on-screen title and labels already work without sound.

## Step 6: thumbnails
Read the thumbnail-design skill first. Make 3 options at 1080x1920 from frames of the user's own clips, no stock or reference imagery. Use Anton at a large size with a thick black stroke, 1 to 3 words, yellow plus white, one focal subject, centred so a 3:4 grid crop survives:
- A: the most dramatic frame with a short punch line.
- B: before and after split top and bottom for the #1 item, with a yellow divider. Usually the best pick when the topic has a visible transformation.
- C: a calm payoff frame with a line that does not reveal #1.
Boost contrast and colour slightly, sharpen, and check a contact sheet at feed size and at the 3:4 crop. Send all three, recommend one, commit to the project folder.

## Step 7: Drive backup and cleanup (only when the user asks)
- Read the target folder from the user's notes. If it holds one subfolder per video, create `<Video title>` inside it first.
- The Drive connector caps a call at 10 MB, about 7.5 MB per file. Files above that are refused and must not be retried, compressed or re-encoded: tell the user, and let them upload by browser or offer to do it by browser.
- Never trust a name match. Hash the file on the device and the staged copy; a download of the same video can differ byte for byte. Upload the device copy (`device_stage_files`) with `base64Content` as `sha256:<hex>:<path>`, `disableConversionToGoogleType: true`, and the real mime type.
- Before deleting anything from Downloads, list the Drive folder and compare `fileSize` with `wc -c` on the device for every file. Delete only exact matches, only files the user named, and keep any file that failed to upload. Deletion needs `device_request_delete_permission`; ask once.
- Downloads usually holds hundreds of unrelated files. Match only the user's clips, final video and thumbnails; leave everything else untouched.

## Final reply
Two or three lines: what was built and where it is, the one thing to check (sound level, AI label), and the next step if any. Do not recap the steps.
