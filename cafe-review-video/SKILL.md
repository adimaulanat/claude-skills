---
name: cafe-review-video
description: Turn cafe/place footage + a Google Maps link into a CSI- and CapCut-backed review script and per-platform copy for confirmation, then render the vertical video after approval.
---

# Cafe / place review video (TikTok, Reels, FB Pro, Shorts)

Input from the user: footage (videos .mov/.mp4 and/or photos) + a Google Maps link to the place.
Output, phase 1: a brief + script + copywriting per platform for confirmation (⏸ stop). Phase 2 (only after the user approves): the rendered 1080×1920 video + final copy kit.

Read the project's own instruction files first (CLAUDE.md, project instructions, copy-style docs); their rules win over this skill. Write everything to the user in casual Indonesian ("kamu"). Never invent facts, prices, wifi/AC claims or affiliate links; every claim on screen or in a caption needs a named source (Google Maps, official menu, a named Google review, or the user's own footage). Ignore attachments the user says were picked by mistake.

## Template rules (read first)

If the project has `claude/template-review-cafe.md`, read it before anything else; where it differs from this skill, the doc wins (it carries the latest insight data and targets). If there is a handoff doc for this video, re-read it right before rendering: it may have been revised during the day. Core rules (v2, 30 Nov 2026):
- Frame 0 is moving video that shows the reason to visit, and what the title claims must be visible in that frame. A 3–5 word title, one claim, no fade, placed at the top (the play button covers the centre), small place name, series label pill.
- Seconds 0–6 are all video, no still photos (not yet tested). All reasons to visit finish before 7 s; price or promo appears before 10 s.
- 20–25 s total (default ≈21 s), no dip-to-black in the first 7 s.
- One place = one reel = one hook. Do not upload two versions with the same body (the second trial got almost no distribution). Test hooks across places, one big change per video.
- The series label pill is on frame 0 and on the end card, and the follow line names the series.
- A drawback that changes who should come (for example: the whole outdoor area is a smoking area) goes on screen and in the caption; drop any angle it contradicts (for example "kids friendly").
- Review cards: max 2, exact Google Maps text, cuts marked, reviewer name and photo blurred unless the user says otherwise; report any cut complaint before rendering; keep one honest note.
- A claim taken from a review says so on screen. A promo needs confirmation from the venue before it can be a hook.
- No voice-over by default (still ask); music is added in the app.
- After 72 h, ask for the insight screenshots and record skip rate, retention at 3 s and 6 s, shares + saves per 1,000 views and follows.

## Phase 1 — Research, script and copy (stop for approval)

### 1. Inventory the footage
- `ffprobe` each video: resolution, fps, duration. Make a 4-frame contact sheet per clip (`fps=4/<dur>,scale=216:384,tile=4x1`) and look at every sheet.
- Photos: note size (iPhone 3:4 = 1932×2576). Map photo names to files by the order the user attached them (attached display order = order of the saved `image.jpg` paths). Double-check by viewing; a wrong mapping happened before.
- Label each clip: what it shows (facade, interior zone, outdoor, mushola, bar, drinks…), usable seconds, people with visible faces (to blur).
- List what's missing (typically: drinks/food, facade/signage).

### 2. Google Maps (in the user's Chrome)
- Open the Maps link. Read with get_page_text: name, rating + review count, price per person (+ "reported by N people"), address, Menu & highlights items, and the review snippets.
- Expand the hours (find the "Show open hours for the week" button; per-day buttons list the hours).
- Pick 2–3 reviews with useful facts (location hint, facilities, parking). Keep reviewer names for the source column.
- Official menu: follow the Menu link (often linktr.ee → a flipbook). Flipbooks are images; search won't work, so page through and zoom. Only use prices you can read clearly; if an item's price is not found, show it without a price.
- Missing footage: Maps photos can't be downloaded into the workspace (googleusercontent is blocked). Offer the user: (a) save "By owner" photos / a highlight photo themselves with a credit line, (b) film it themselves, or (c) replace with existing footage. Default if they skip: replace with their own footage.

### 3. TikTok Creator Search Insights (CSI)
- Web URL: `https://www.tiktok.com/csi/search?keyword=<kw>` (wait ~5 s, then get_page_text). `/tiktokstudio/inspiration` is a different page.
- Search 5–8 keywords, always including one per facility angle the footage shows (e.g. `cafe <city> view alam`, `cafe <area> atas`, `cafe <city> rooftop`, `cafe <city> kids friendly`, `cafe cozy di <city>`), plus the generic ones: `cafe <city>`, `coffee shop <city>`, `tempat nongkrong <city>`, `cafe aesthetic <city>`, `<area/landmark>`, `<cafe name>`, and an angle that fits the place (e.g. `coffee shop hidden gem <city>`, `wfc cafe <city>`, `library cafe <city>`).
- Record popularity + growth % for every phrase and mark which ones the footage and a named source can back; phrases with 0 volume or no matching footage are not used. Record the audience (country, age). Choose the angle where the phrase matches the place AND has growth (a source must back the angle, e.g. a review saying the place is hidden).
- Open the 1–2 best topics (click the topic name) → read Locations, Age, and **Related videos**. The thumbnails there are not links: click one to open the video overlay, then get the links with JS: `[...document.querySelectorAll('a')].filter(a=>a.href.includes('/video/')).map(a=>a.href)`.
- If TikTok shows a CAPTCHA, do not solve or work around it: ask the user to solve it in that tab and do the other work meanwhile.
- Watch the top 3–4 related videos: open each, pause, seek (`v.currentTime=…`) and zoom on the player at ~0.5 s, middle, end. Note: duration, VO or not, title style at frame 0, per-clip text, end card, sound (see §7 for how to read it), likes/saves/shares.
- **Caption style (for the copy):** from each top related video (and 2–3 more from the main topics), read the full caption (click "more" / get_page_text) and record in a table: opening phrase, how the search phrase is placed, words/slang used (e.g. "hidden gem", "syahdu", "adem", "save dulu", "wajib cobain", "pewe"), emoji (which ones, where, how many), CTA, 📍 location format, hashtags (count + which), caption length. Also note which CSI phrases rank as search terms to put in hashtags.

### 4. CapCut templates
- **Measure the template's transitions instead of guessing.** Open the template preview in the browser, sample frames on a canvas (every frame near each cut) and classify by frame difference: hard cut = single-frame diff ≥ 40; dip-to-black = luminance drops < 15 over 0.3–0.5 s; blur = diff 20–50 for 3–6 frames; dissolve = diff 10–20 for 4–5 frames. Record clips, duration, uses and the transition sequence per template in a project doc.
- Cafe templates that cut every ~3.5 s alternate dip-to-black 0.5 s · blur 0.5 s · dissolve 0.45 s; fast hard-cut templates suit fast footage, not slow pans (a hard cut chops a pan in half).
- capcut.com web search for cafe terms returns mostly unrelated templates. Check the known cafe template and record its current uses: **Cafe Visit Vlog** — 8 clips, 0:30, 9:16: https://www.capcut.com/template-detail/aesthetic-cinematic-8clip/7571775010994539829 . Also try 1–2 searches (`cafe vlog`, `hidden gem cafe`) and note any relevant template with clips/duration/uses.
- Blend: clip structure/pacing from the CapCut template (≈8 clips × 3.5–4 s) + hook and text style from the top CSI videos.

### 5. Brief + script + copy ⏸
Save to the project as `claude/brief-review-<slug>.md` with sections: CSI data table · reference videos table · caption-style table · CapCut template table · facts + source table (plus a ❌ do-not-use row) · footage gaps · script table `# | sec | footage | on-screen text | transition out (| VO if used)` · **copy per platform** (below) · sound suggestion (sound from the top reference video; added in-app, never rendered).

Footage rules for the script: one angle per zone (never two clips of the same wall, pan or position; drop the duplicates and say which); a photo can fill a missing shot after second 6 only, about 1.5 s, with a slow zoom 100→107% and every visible face blurred.

Default script pattern (≈21 s):
1. 0–3 s: moving hero shot + 3–5 word uppercase claim (use the CSI phrase when it fits) + small place name + series label.
2. 3–4.5 s and 4.5–6 s: two more reasons to visit, video, short lowercase label + one emoji.
3. 6–8 s: seating or wide shot with starting price and opening hours.
4. 8–12.5 s: two review cards, 2.25 s each.
5. 12.5–14 s: one facility. 14–17 s: the drink or food ordered.
6. 17–21 s: darkened wide shot, end card of at most 5 lines (name · price and hours · the one thing to know · 📍address · "follow buat [series] berikutnya" pill), then one genuine question from ≈18.5 s, centre-aligned, below the play-button area and clear of the right 12%.

### 6. Copywriting per platform
Titles: give 4–5 options as a table `title | characters | search phrase it carries (with CSI volume) | angle` and mark one pick. Lead with the strongest CSI phrase; a question hook is the default.

Write in the voice found in the caption-style table: same kind of opening, the same slang and emoji style (pick emoji the reference captions actually use; don't add emoji they never use; keep to roughly their count). First person "aku" for a personal account. Every fact must be in the facts table. No engagement bait ("like kalau setuju"), no hashtag walls, no unrelated tags. Under each platform block, add one line "Gaya dari: @akun1, @akun2" naming the reference captions it follows.

- **TikTok:** title/hook line (≤ ~60 chars, the CSI phrase first) · caption: sentence 1 = CSI phrase + place hint, then 2–3 highlights, price + hours, a save/visit CTA in the reference style, 📍name + street · 3–5 hashtags mixing the top CSI phrases (e.g. #hiddengembandung #cafebandung #tempatnongkrongbandung) · cover text (≤ 5 words).
- **Instagram Reels:** first ~125 chars carry the hook + CSI phrase (that's what shows before "more"; if the on-screen hook wording has no CSI topic, use the closest phrase that does and that the footage backs, and tell the user) · rest of the caption · 📍 line · ≤ 5 hashtags · cover title · location tag suggestion.
- **Facebook Pro:** sentence 1 = place name + main keyword + hook, keyword appears twice naturally · ≤ ~5 lines · one genuine question · 3 hashtags · native upload of the rendered mp4.
- **YouTube Shorts** (if the account posts there): title ≤ 100 chars with the CSI phrase in the first ~40 chars and 2–3 hashtags at the end of the title · description: first sentence = main keyword in a normal sentence, address + hours, no hashtags in the description · pinned comment = one genuine question.
- Per platform note: AI label ON only if an AI voice-over or AI visuals were used; credit line in the caption if a Maps photo is used ("foto: Google Maps / <nama>").

### 7. Sound
Sound is added in the app, never rendered. Pick it from evidence the person can check, never from a promise:
- TikTok Creative Center no longer lists trending songs (the music page redirects to hashtags), so use the sound's own page (`tiktok.com/music/...`: number of videos) plus the sounds used by the top related CSI videos of the same area. Open each video URL directly and read its own sound and stats from the page data: `JSON.parse(document.querySelector('#__UNIVERSAL_DATA_FOR_REHYDRATION__').textContent).__DEFAULT_SCOPE__['webapp.video-detail'].itemInfo.itemStruct` (`music.title`, `music.authorName`, `music.id`, `createTime`, `stats`). Do not rely on `a[href*="/music/"]` alone: it also lists sounds of other videos on the page.
- Give 2–3 sounds with link, video count, which cafe video used it and that video's numbers, and a one-line mood match. State that the sample is small and that nobody can guarantee a viral probability (say so plainly when asked for ">90%"); do not call a sound "rising" without trend data.
- For Instagram, prefer released songs: a TikTok original sound ("suara asli") can't be picked in Instagram. Tell the user to search the title in Instagram's music library, say that availability wasn't checked unless it was, and say that you haven't listened to the song.

Then ask with AskUserQuestion (max 3): which account (personal is the default for place reviews) · VO or text + music (top CSI hidden-gem videos usually have no VO) · how to fill missing footage. Stop and wait for approval of the script and the copy.

## Phase 2 — Render (only after approval)

Build with Python + Pillow + ffmpeg, where the footage is (the user's computer when its folder is connected, otherwise the workspace). iPhone HEVC 10-bit HLG clips need a tonemap to SDR first (zscale + hable). If ffmpeg rejects `-fps_mode`, use `-vsync vfr`. `build-example.py` in this folder is the working build from the first video (Tedja Coffee Kiara Artha): copy it, then change the `segs` table (footage, seconds, text) and the photo map. Its layout and timing predate the v2 rules above, so where they differ, follow the rules.
- Per video clip: `vidstabdetect=shakiness=6` → `vidstabtransform=smoothing=18:optzoom=1:interpol=bicubic`, `scale=1080:1920:flags=lanczos`, grade `eq=contrast=1.06:saturation=1.12:brightness=0.01,unsharp=5:5:0.6:5:5:0.0`, 30 fps. Short clips: slow slightly with `setpts=PTS/<speed>` (keep speed ≥ ~0.9) or pair with a photo.
- Per photo: crop 3:4 → 9:16 (1449×2576 centered), upscale to 2160×3840, `zoompan` 1.00→1.07 over the segment, same grade.
- Text: render PNG overlays with Pillow — Poppins Bold (titles, 96 px) and Poppins Medium (labels 50–52 px, info 42 px), emoji from NotoColorEmoji (size 109, crop + resize), soft drop shadow. Labels centred at y≈1190; title block at the top (starts at y≈260). Keep out of the bottom 15% and right 12%.
- Readability: soft blurred dark band behind labels (alpha ~105, blur 38). Segments join with `xfade` (fadeblack for dip, fade for dissolve) and a gblur-based blur transition (A → A-blur → B-blur → B); the title overlay fades out after the first transition. **No solid black card** — the user rejected it; for the end info darken the clip instead (`eq=brightness=-0.09,vignette=PI/4`) and keep the shadow.
- Labels fade in 0.25 s, but the **title on segment 1 has no fade** (must be fully visible at frame 0). Continuation segments of the same label don't fade again.
- Encode each segment `libx264 -preset veryfast -crf 16`, join the segments (concat `-c copy` when there are no transitions, `xfade` otherwise), add a silent AAC stereo track (`anullsrc`) + `-movflags +faststart`. No music, no VO rendered unless the user chose VO.

QA before sending: build a contact sheet (`select=eq(n,…)`, tile) at about 25 points (every segment plus the middle of every transition) and look at it — title visible at frame 0, every label readable over bright skies/busy walls, correct footage per label, no unblurred faces, 1080×1920 30 fps, ≤ 40 s. Re-check the copy against the final cut: anything replaced or cut from the video (e.g. a drink shot) is also removed from the captions.

Deliver: the mp4 with SendUserFile + the final copy kit (all platforms) in the reply or the brief doc, a short summary of what was replaced and the HD steps, and upload notes (sound in-app at 10–15%; AI label only if AI VO or AI visuals are used). Update the brief doc status in the project (decisions, what was replaced, final copy).