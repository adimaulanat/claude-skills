---
name: cafe-photo-carousel
description: Turn cafe/place photos and video clips into a TikTok/Instagram photo carousel in a proven viral editing style. First judges whether the footage fits the style; if not, asks before researching a better-matching reference.
---

# Cafe photo carousel (TikTok photo mode, Instagram carousel)

Input: photos and/or short video clips of one cafe or place, plus its name. Output: numbered slides (1080×1920 for TikTok,
1080×1440 or 1080×1350 for Instagram), a contact sheet, and the build plan, for approval before anything is posted.

Read the project's own instruction files first (CLAUDE.md, project instructions, copy and privacy rules); their rules win.
Talk to the user in their language (casual Indonesian "kamu" if the project uses it). Never invent the city, area, prices
or facilities on a slide: every word on screen comes from the user, the footage itself, or a named source. Claude never posts.

Files in this folder: `styles.md` (style catalogue with reference posts and fonts), `fit_check.py` (measures the footage),
`build_carousel.py` (renders slides from a JSON plan). Needs Python 3 with Pillow and numpy, ffmpeg for video, and the
TikTok Sans font (Google Fonts, OFL; download the 600 weight or convert `@fontsource/tiktok-sans` woff with fontTools).

## 1. Inventory and measure
- Map attachments to files by attach order, then view them; never trust names alone.
- Run `python3 fit_check.py <out> <files...>`. It samples videos at 1 fps and reports per shot: sharpness, exposure,
  blown/crushed %, near-duplicates, and the count of usable unique shots, plus `fit_contact.jpg`. Look at the contact sheet.
- Label every shot: facade/exterior, interior wide, detail/decor, drink/food, signage, spot photo, people. Note screens or
  documents that show private data (laptop code, receipts, IDs): they get blurred unless the user says otherwise.
- Faces: follow the project's rule. Do not add stickers or blur faces unless the project or the user asks for it.

## 2. Fit check against the target style ⏸
Default target is style A (quiet photo dump, see `styles.md`). Score each item pass / weak / fail and show the table:

| Criterion | Pass when |
|---|---|
| Hero cover | one shot is strong on its own: facade or exterior, golden/blue hour, or an atmospheric frame (window light, reflections) |
| Count | ≥ 6 usable unique shots after dropping blur, dark/blown frames and near-duplicates (video frames count) |
| Coverage | at least 4 of: exterior, interior wide, decor detail, drink/food, signage, spot photo |
| Light and colour | not dark, noisy or flat; the place has a colour or material identity a grade can carry |
| Self-explanatory | the appeal is visual. If the selling point is information (price per hour, a playground, menu, rules, facilities) the photos cannot say it without text |

- Verdict **fit**: no fail and at most one weak → go to step 3.
- Verdict **not fit**: any fail, or two or more weak. Explain which criteria failed in one short list, then ask with
  AskUserQuestion (plain text if the tool is missing): "Footage kurang cocok untuk gaya A. Cari referensi editing yang lebih cocok?"
  Options: **Cari referensi baru** (recommended) · **Pakai gaya lain dari katalog** (B/C/D in `styles.md`, name the best one and why) ·
  **Tetap gaya A** (say what will look weak). Do not research or render before the answer.

## 3. Find a better reference (only when the user chose it)
- In the user's signed-in browser: TikTok search, **Photo** tab (`https://www.tiktok.com/search/photo?q=<kw>`), for 2–3 queries
  built from the place's real selling point (e.g. `cafe playground <city>`, `cafe murah <city>`, `menu cafe <city>`), plus
  Instagram hashtag pages (`/explore/tags/<tag>/`). Scroll, then read like counts from the result cards with JS; on Instagram
  fetch each carousel's `/p/<id>/` page and read the meta description for likes.
- Open the top 3–5: build a contact sheet of all slides in the page (collect `img` with naturalWidth ≥ 500 into a fixed overlay
  and screenshot; drop thumbnails from the recommendation rail), zoom the cover and one inner slide to read type.
- TikTok Creator Search Insights (`https://www.tiktok.com/csi/search?keyword=<kw>`, wait ~6 s, get_page_text) for the cover phrase.
- Record each reference: link, likes · saves · shares, slide count, layout, text position, font look-alike (prefer Google Fonts;
  name a paid font only with its price from the foundry or store page), grade. Add the new style to the project's notes and
  propose it with the same fit table. If it needs a layout the builder lacks (collage, info card), extend `build_carousel.py`.

## 4. Plan and preview ⏸
- Slide order for one place (style A): hero cover with the search phrase → exterior + "📍 name" → interior wide → decor →
  signage/detail → drink or POV → spot photo → closing signage. Drop weak or duplicate shots; 7–12 slides.
- Video clips: give a `t` window; the builder takes the sharpest frame in it. Prefer clips for angles the photos miss.
- Cover phrase: a real search phrase from CSI that the place can back. If the city or area is not confirmed by the user or a
  source, ask before rendering; never assume it.
- Write `plan.json` (schema at the top of `build_carousel.py`), run `python3 build_carousel.py plan.json`, then view
  `contact.jpg` and every slide with text at full size. Text must not touch a logo or busy area; set `y` by hand if auto fails.
- Send the contact sheet + cover + text slides. Stop for approval; apply changes and re-render only the affected slides.

## 5. After approval
- Render the Instagram size too if asked (`"size": [1080, 1440]`, re-check text positions).
- Copy: a searchable TikTok title (project rules: keyword first, ≤ 70 characters if the project says so), caption, alt text per
  Instagram slide. Use the project's copy skill if one exists.
- Save the plan and slides in the project's output folder; report where they are. The user uploads and posts.
