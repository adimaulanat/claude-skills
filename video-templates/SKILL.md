---
name: video-templates
description: >
  Catalog of every video template/look still in The Techno Hype repo (HyperFrames; OpenDesign for concept
  boards only) and how to generate a new video from one. Use at the brief or scaffold step, when picking a
  look, or when asked "template apa yang cocok", "pakai OpenDesign?", "bikin video baru dari template X",
  or which topic fits which style.
---

# Video templates: which look, how to start

Since 7 Nov 2026 the repo has **one renderer: HyperFrames** (HTML + GSAP, `hyperframes/<slug>/`). Remotion
was removed; its looks (R1 Hype Yellow, R2 ranked list, R3 Clean Lab compare, R4 persistent stage, R5 paper
desk, R6 Clean Tech / Hype Sticker, R7 cel, R8 Float clay, X1 Three.js device) are retired because those
videos were already published and nothing in them was ported. Their code is in git history before that date
(`git log --diff-filter=D -- src/shared`). To bring one back as a HyperFrames look, rebuild it from the video's
`beats.md` with the `remotion-to-hyperframes` or `reverse-any-video` skill; do not reinstall Remotion.

**Exception: place reviews** (`review-*`: cafe, WFC spot, padel court; personal account) use none of the
looks below. Follow [docs/cafe-review-template.md](../../../docs/cafe-review-template.md) (Python + Pillow +
ffmpeg, no logo outro).

The production steps and ⏸ checkpoints stay in `CLAUDE.md`; this skill only answers "what do I build it
with" (brief, step 0) and "what do I copy" (scaffold, step 1).

## 0. Design kit (Unvibe, decided by Adi 12 Dec 2026)

Every new render follows [docs/design-kit/unvibe.md](../../../docs/design-kit/unvibe.md) (skill `/unvibe`);
photo slideshows, carousels and flyers follow
[docs/design-kit/flyer-carousel.md](../../../docs/design-kit/flyer-carousel.md) (skill `/flyer-carousel`).
`_paper-duel`, `_brand-night` and `scripts/hyperframes/logo-outro.mjs` already follow it. What that means
in the starters:

- **Fonts:** Anybody 800 for headlines and numbers, Atkinson Hyperlegible 400/700 for text, chips and
  captions (woff2 in the starter's fonts folder). Anton, Poppins, Montserrat, Inter and Playfair stay in the
  repo for old videos only.
- **Colour:** no gradients (Brand Night sky is flat `--bg`), cool palette, no amber (`--amber` is gone from
  Paper Duel; Brand Night `--warn` is pink `#f472b6`). `#FFE600` stays as the brand accent (Paper Duel `--yel`,
  stamp text, logo outro accent).
- **One highlight idea:** a hand-drawn circle around one key word per beat at most, drawn in with
  stroke-dashoffset; the word itself stays ink/`--fg`. Paper Duel: teal `circ()` + `drawCirc()`. Brand
  Night: `--highlight` `circle()` in `compositions/beat.html`. No per-word yellow marker, coloured word or
  underline; captions are plain word by word.
- **Paper Duel claim colour:** `--claim` blue `#1D4ED8` only for the claim's numbers (price, fps).
- **No labels or emoji:** no "ORANG LAIN" / "AKU" pills or other eyebrow labels (Paper Duel uses a
  sentence-case `tagp()` note such as "Kata orang soal [PRODUK]"), no middot rows, no emoji icons on frames.
- **Motion:** 150–400 ms, 16 px or less, no overshoot (`power3.out`/`expo.out`; no `back.out`, `elastic.out`,
  spin or scale slams). Scene transitions are crossfades with at most a 16 px drift (`seam()` in Paper Duel,
  `whip()`/`cardIn()` in Brand Night); no full-screen whips, pushes, blur or smear.
- **Logo outro:** `logoOutro()` gives the Unvibe card (Anybody, no glow, no spin). `logoOutro({ legacy: true })`
  only for re-rendering an old video.

`_papan-taktik` (H5) was re-skinned the same day. The other looks (H1, H2, H3) were built before 12 Dec 2026 and still use their old fonts, colours and
motion. Reusing one for a new video means re-skinning it to the rules above first (audit it with `/unvibe`).
Old videos are not re-rendered.

## 1. Pick the look

| Question | Look |
| --- | --- |
| Product or price video with a claim to check, a Rupiah figure, no recording (#SebelumBeli S1, S2)? | **H6 Paper Duel** (default of `new-video`) |
| Short tip with Adi's own screen recording (#TechMudah, #AIGampang)? | **H4 Brand Night** |
| Scam & shield, chat/file cards, phone UI (#TechAman)? | **H1** |
| Built on real geodata or charts (#BedahIsu)? | **H2** |
| Number-heavy A vs B, stat panels? | **H3** (or H4 with stat beats) |
| Product or price video with a phone hero? | **H6 Paper Duel** (swap the "FOTO PRODUK" box for the official render); number-heavy: H3 |
| The look itself is still open: you want 2-3 concepts to choose from? | **OpenDesign** first, then build in HyperFrames |
| Cafe or place review from Adi's own footage (personal account)? | None: [cafe review template](../../../docs/cafe-review-template.md) |
| Photo slideshow, carousel or flyer 1080x1350 | none: `/flyer-carousel`, starter `carousels/_flyer-starter/carousel.html` |

A hand-written HyperFrames project is one `build.mjs` that writes `index.html` with a single paused GSAP
timeline. It reads the voice (`public/videos/<slug>/voice.<v>.mp3`) and words
(`src/videos/<slug>/data/words.<v>.json`). Each variant is its own build + render (`node build.mjs <variant>`,
`--thumb` for the thumbnail). Shared: `scripts/hyperframes/logo-outro.mjs`, `brand.json`.

**OpenDesign** is not a final renderer in this repo. Concept boards (`iklan-muncul-hp-android`, boards A/B/C)
were its main use; as a template source it gave "Vignelli" for `galaxy-a18-vs-a08`. Prompts and checklist:
`docs/opendesign-prompt-template.md`.

## 2. Template catalog

Every Short is 1080x1920 at 30 fps and ends with the 2 s black logo card.

### H4 · Brand Night tips — HyperFrames — ref `hyperframes/elevenlabs-suara-ai/`, starter `hyperframes/_brand-night/`
- **Look (since 12 Dec 2026):** flat dark navy sky `--bg` with static stars and one 16 px drift, an Anybody 800
  headline at the top (also the captions, Atkinson Hyperlegible for text), one hand-drawn `--highlight` circle
  around the key word, one dark card below holding a cropped real screen recording or a drawn component;
  16 px crossfade turns between beats (no blur); synth hit/whoosh SFX; ends with the 2 s logo outro. Rules:
  [docs/brand-night-design-system.md](../../../docs/brand-night-design-system.md).
- **Cocok:** S3 / #AIGampang / #TechMudah tool tips with Adi's own screen recordings (ElevenLabs voice-over,
  app how-tos), 40–60 s, cost-and-license style proof beats.
- **Jangan:** product or price videos, two-phone comparisons (R1, R3, R4); anything without a real recording
  to put in the card.
- **Start:** copy `hyperframes/_brand-night/`, then `node scripts/hyperframes/logo-outro.mjs hyperframes/<slug>`.

### H6 · Paper Duel — HyperFrames — ref `hyperframes/ps5-buat-gta6/`, starter `hyperframes/_paper-duel/` (default)
- **Look (since 12 Dec 2026):** format "Orang lain vs aku": paper `#F7F6FA`, a white card (top, the claim or
  what others do, introduced by a sentence-case `tagp()` note, no "ORANG LAIN" tag) over a teal `#0F766E` card
  (bottom, what we checked), ink `#14121A`, `--claim` blue `#1D4ED8` for the claim's numbers, `#FFE600` on the
  ink stamp; Anybody 800 + Atkinson Hyperlegible. Plain word-by-word captions, one teal hand-drawn circle
  (`circ()`) as the highlight. Price slam, counter reel, stamp, struck-out claim, all without overshoot;
  crossfade seams with a 16 px drift; synthesised SFX in `assets/sfx/`, 2 s logo outro.
- **Starter:** generic `build.mjs` (slug taken from the folder name) with four example beats (hook with cover,
  price slam + "aku cek dulu_", number vs number + "Sama: N fps" stamp, CTA + loop); every per-video spot is marked
  `EDIT`. Placeholder "FOTO PRODUK" boxes; no official assets. More beat patterns (two columns, price bars,
  box that opens, pills, strip, ring) are in the reference's `build.mjs`. `src/videos/_paper-duel/` brings
  `beats.md` and `tts.json`.
- **Cocok:** #SebelumBeli S1 / S2: is it worth it, A vs B, claim vs check, always with a Rupiah figure and a
  source line. Needs an ElevenLabs voice-over (AI label on); `free`, all `drawn` + official product renders.
- **Jangan:** tips that need Adi's screen recording (H4), scam chats (H1), data maps (H2).
- **Start:** `npm run new-video -- <slug>`, then voice + `words.<v>.json`, then `node build.mjs a`.

### H5 · Papan Taktik Biru — HyperFrames — ref `hyperframes/persib-acl-two/`, starter `hyperframes/_papan-taktik/`
- **Look (since 12 Dec 2026):** 2D flat, blue ink `#171B87` on `#F2F3FA`, yellow accent, steel safe instead of brown;
  Anybody 800 + Atkinson Hyperlegible. Drawn characters (`pemain`, `pelatih`) and props in `kit.mjs`, eight scenes joined
  by 16 px crossfades, characters act with single arm raises and blinks only (no hops, walk cycles or loops), plain
  captions from `words.json`, one hand-drawn circle on the hook word, synthesised SFX, 2 s logo outro.
- **Cocok:** explainers with a story and a cast: a club, money, a rule or ranking change, 90-110 s,
  ElevenLabs voice-over (AI label on). No footage needed (`free`, all `drawn`).
- **Jangan:** product or price videos, anything that needs Adi's screen recording, real logos or crests
  (the persib video uses none).
- **Start:** `npm run new-video -- <slug> --template papan-taktik`, then follow README "Papan Taktik Biru".

### H1 · Scam & shield cards — HyperFrames — ref `hyperframes/penipuan-whatsapp/`
- **Look (pre-Unvibe, re-skin before reuse):** light `#F8FAFC`, white cards, ink `#0F172A`, Poppins + Anton. Red `#DC2626` for the scam
  half, emerald `#059669` for the protection half; the caption highlight switches colour at the turn
  word. Drawn chat/file cards with inline SVG icons; slam, stamp, pop, tap ripple.
- **Extras:** `compose-music.mjs` (music bed, ducked under the voice via `hyperframes-audio`).
- **Cocok:** S4 modus & tameng, #TechAman: WhatsApp/.apk scams, fake courier, OTP theft, phishing
  links. A `paid` photoreal hook fits here (plan in its `beats.md`).
- **Jangan:** product videos.

### H2 · Data map issue — HyperFrames — ref `hyperframes/karhutla-bencana-nasional/`
- **Look (pre-Unvibe, re-skin before reuse):** Indonesia province map (indonesia-geojson, Natural Earth) + NASA FIRMS points built by
  `prep-data.mjs` into `data/map.json`; drifting smoke, burn pulses, counters, PERLU/TIDAK split,
  stamps. Ember `#FF5A1F`, paper `#ECE5D8`, ink `#16110E`, Barlow Condensed.
- **Cocok:** #BedahIsu (pro vs con, viewer votes in comments), any issue with public geodata: flood,
  karhutla, internet coverage, price per province, election-style splits.
- **Note:** no `package.json`; it ran with `npm exec hyperframes@0.8.161`.

### H3 · Vignelli Swiss grid — OpenDesign template → HyperFrames — ref `hyperframes/galaxy-a18-vs-a08/` + `src/videos/galaxy-a18-vs-a08/OPENDESIGN-PROMPT.md`
- **Look (pre-Unvibe, re-skin before reuse):** Swiss grid, curtain wipes, side bars, giant-number stat panels, expo eases; re-skinned to
  Clean Lab. Main composition + `compositions/overlays.html` + `compositions/captions.html`.
- **Cocok:** number-heavy comparisons and spec stats (battery mAh, price gaps), an S2 alternative
  to R4.
- **Status:** TEST preview only (`videos/galaxy-a18-vs-a08/*opendesign-preview*`).

### 2b. OpenDesign catalog: what fits this channel

Checked 22 Oct 2026 with `list_plugins` / `list_skills` (465 plugins, 169 skills). Only **Vignelli**,
**Play Mode** and **WeRead year-in-review** are native 9:16; the other `video-template-frame-*` are 16:9
presentation frames and need "recompose for 1080x1920" in the prompt.

| OpenDesign template / skill | Use it for | Lands in |
| --- | --- | --- |
| Vignelli (`video-template-frame-vignelli`) | number-heavy comparisons, stat panels | H3 |
| Play Mode (`video-template-frame-play-mode`) | S3 tips: elastic pills and stickers, a motion reference | H4 |
| Data Rollup (`video-template-frame-data-rollup`) | NUMBER-SLAM: battery, price gap count-up | any beat |
| Decision Tree (`video-template-frame-decision-tree`) | S3 diagnosis ("iklannya muncul di mana?"), "HP mana buat kamu?" | H4 |
| NYT Data Chart / NYT Graph (`video-template-frame-data-chart-nyt`, `-nyt-graph`) | #BedahIsu trends, bars per province | H2 |
| Pentagram Stat (`video-template-frame-pentagram-stat`) | one big stat (benchmark, mAh) | any comparison beat |
| Takram Organic (`video-template-frame-takram-organic`) | #TechAman "cara kerjanya" (SIM swap, OTP), #AIGampang | alternative to `/anatomy` |
| `chat-motion-overlay` skill | S4 WhatsApp scam chats  | H1 |
| Kinetic Type, Glitch Title | a hook or re-hook beat only, never a whole video | any |
| Social Carousel, Xiaohongshu cards | concept reference for a carousel only | final build with `/flyer-carousel` |

**Skip:** every Seedance/cinematic prompt template (generated photoreal people and products: AI label,
paid mode, against "never generate a phone"); Light-Leak Cinema (16:9 letterbox); Bold Poster, Warm
Grain, Build Minimal, Electric Studio (luxury presentation looks, off-brand); Logo Outro (we have
`logo-outro.mjs`); macOS Notification (not Android); X/Reddit post cards unless the post is real and sourced.

### Don't repeat
- **poco-x8-pro** (built outside the repo, `~/Video Generation/poco-x8-pro/`): stock-style clips with
  the spec sheet read out. A retention loser and what Meta treats as unoriginal.
- **hp-10-10 pre-roll cover**: 2.6 s of silence before the voice.

## 3. Default look per pillar x format

| Format | #SebelumBeli | #TechMudah / #AIGampang | #TechAman | #BedahIsu |
| --- | --- | --- | --- | --- |
| S1 worth it? | H6 | - | - | - |
| S2 A vs B | H6 (H3 if number-heavy) | H4 | H4 | H2 (pro vs con) |
| S3 one problem one fix | - | H4 (with Adi's screen recording) | H4 | - |
| S4 scam & shield | - | - | H1 | - |
| S5 series part | H4 per item | H4 | H1 or H4 | H2 |
| S6 cut from long-form | same look as the long-form | | | |
| L1-L4 long-form | not built yet (1920x1080 HyperFrames) | | | |

If two topics in one batch land on the same look, keep it: it is cheaper the second time.
A new look needs Adi's OK at the brief.

## 4. Generate a new video from a look

Put `template: <code> (ref <slug>)` in the header of `src/videos/<slug>/beats.md`, and add a `template`
column to the brief table. Script, voice and `words.json` (CLAUDE.md steps 2-5) are the same for every look.

### HyperFrames (H1-H6)
1. `npm run new-video -- <slug> [--template brand-night|papan-taktik]` copies `hyperframes/_paper-duel` (default, or the chosen `_<name>` template) to `hyperframes/<slug>/`, creates
   `src/videos/<slug>/` (`beats.md`, `data/`) and `public/videos/<slug>/`. Add `COPY.md`, `tts.json` and
   `data/words.<v>.json` as the steps go.
2. For H1/H2/H3 instead copy `build.mjs`, `package.json` (H2 has none) and `.gitignore` from the ref to
   `hyperframes/<slug>/`. H2 also needs `prep-data.mjs`; H1 optionally `compose-music.mjs`; H3 the
   `compositions/` folder.
3. In `build.mjs`: change the slug, the cue words (`TA(word, after)`), copy, palette and assets.
   Keep the 2 s outro from `scripts/hyperframes/logo-outro.mjs` (reads `scripts/hyperframes/brand.json`).
4. `node build.mjs <variant>`, then `npx hyperframes check --json`, then render straight to
   `videos/<slug>/<slug>[-<variant>].mp4`. Thumbnail: `node build.mjs <variant> --thumb` (H1, H2;
   H3 has no `--thumb` yet). Without a voice the build runs on word times estimated from `tts.json`:
   fine for layout checks, never for a render.
5. Never edit `index.html`: it is generated.

Skills: `hyperframes` (entry point), `hyperframes-core`, `hyperframes-animation`, `hyperframes-audio`. For the beats table and feedback loop use `narrated-shorts`.

### OpenDesign (look still open, or an OpenDesign gallery template)
1. Run the "Before the run" checklist in `docs/opendesign-prompt-template.md` (high-res assets,
   design system off, fonts attached).
2. Fill prompt A (concept board) or B (template build) from that doc and save it as
   `src/videos/<slug>/OPENDESIGN-PROMPT.md`.
3. Through the OpenDesign tools: `list_agents` → `collect_brief` → `start_run`; check the result with
   `list_files` (a run can report `failed` after writing every file).
4. **⏸ Adi picks a concept** (part of the brief checkpoint).
5. Record the choice in `beats.md`, section "Design: Concept X (chosen <date>)", with what was
   borrowed from the other boards (see `iklan-muncul-hp-android/beats.md`).
6. Build the chosen look with the HyperFrames steps above. Don't ship an OpenDesign
   render directly: it skips the variants, the retention gates and `videos/<slug>/` delivery.

## 5. Related docs
- Modelling a video on another creator's video (reference Short/Reel): skill `mirror-video`.
- Design kit: `docs/design-kit/unvibe.md` (`/unvibe`), `docs/design-kit/flyer-carousel.md` (`/flyer-carousel`).
- Motion rules: `docs/motion-studio.md` §2–§3 (banned defaults), §6 (tools); since 12 Dec 2026 Unvibe rule 9 wins.
- Beat types and frame zones: `docs/retention-playbook.md` §B.
- Pillars and the Indonesia-context test: `docs/facebook-pro-playbook.md` §3.
