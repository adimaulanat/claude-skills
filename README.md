# Claude Code Skills for Video

[Claude Code](https://claude.com/claude-code) skills for making narrated vertical videos (YouTube Shorts, Instagram Reels, TikTok) with [HyperFrames](https://github.com/heygen-com/hyperframes): storyboard to video, narrated explainers, mirroring a reference video, and platform captions that read like a person wrote them.

![Storyboard to video: five frames of a narrated 9:16 explainer drawn in code with HyperFrames](storyboard-to-video/example-strip.jpg)

## Skills

| Skill | Use when |
|---|---|
| [mirroring-reference-video](mirroring-reference-video/SKILL.md) | Someone shares a reference video, ad, Reel, Short or TikTok and wants their own video to follow its structure, pacing or visual style |
| [writing-platform-copy](writing-platform-copy/SKILL.md) | A finished video or post needs titles, captions, descriptions, tags or pinned comments for YouTube, TikTok, Instagram, Facebook, X, Threads or LinkedIn, in everyday language |
| [storyboard-to-video](storyboard-to-video/SKILL.md) | Someone gives a storyboard or scene-by-scene prompts plus a voice-over script and wants one narrated video drawn in code, with fact-checked claims |
| [drafting-threads-overview](drafting-threads-overview/SKILL.md) | A finished video or project should get a Threads thread that walks through how it was made, with posts that can be quoted later; Claude drafts and fills the composer, the author posts |
| [cafe-review-video](cafe-review-video/SKILL.md) | Someone has footage of a cafe or place plus its Google Maps link and wants a review Short/Reel/TikTok: researches TikTok Creator Search Insights and CapCut templates, writes the script and per-platform captions for approval, then renders the 9:16 video |
| [tiktok-performance-diagnosis](tiktok-performance-diagnosis/SKILL.md) | A TikTok account's videos don't get views or hold viewers: reads TikTok Studio per-post retention, diagnoses the cause, proposes 3 niche hooks, then verifies every suggestion against viral videos in Creator Search Insights and critiques each hook (three layers, anti-patterns) |
| [cafe-photo-carousel](cafe-photo-carousel/SKILL.md) | Someone has photos or clips of a cafe or place and wants a TikTok/Instagram photo carousel in a proven viral style: checks whether the footage fits the style, asks before researching a better reference if it doesn't, then renders the slides for approval |
| [narrated-shorts](narrated-shorts/SKILL.md) | Making or revising a narrated vertical (9:16) Short, Reel or TikTok explainer in HyperFrames, or feedback on a render says a scene is dead, jumps at a cut or looks like AI slop |
| [ranking-video](ranking-video/SKILL.md) | Someone has a set of clips and a ranking list (top 5, top 6, any topic) and wants a 9:16 ranking short: checks the clips, studies a reference template, builds the video with a numbered list that fills in as items play, then writes the caption and three thumbnail options, and backs the files up to Drive |

## Install

Clone this repo, then link or copy a skill folder into your Claude Code skills directory:

```bash
git clone https://github.com/adimaulanat/claude-skills.git ~/claude-skills
ln -s ~/claude-skills/mirroring-reference-video ~/.claude/skills/mirroring-reference-video
ln -s ~/claude-skills/writing-platform-copy ~/.claude/skills/writing-platform-copy
ln -s ~/claude-skills/narrated-shorts ~/.claude/skills/narrated-shorts
ln -s ~/claude-skills/storyboard-to-video ~/.claude/skills/storyboard-to-video
ln -s ~/claude-skills/drafting-threads-overview ~/.claude/skills/drafting-threads-overview
ln -s ~/claude-skills/cafe-review-video ~/.claude/skills/cafe-review-video
ln -s ~/claude-skills/tiktok-performance-diagnosis ~/.claude/skills/tiktok-performance-diagnosis
ln -s ~/claude-skills/cafe-photo-carousel ~/.claude/skills/cafe-photo-carousel
ln -s ~/claude-skills/ranking-video ~/.claude/skills/ranking-video
```

Start a new Claude Code session; the skill then shows up in the skill list.

Works with: Claude Code, HyperFrames, ElevenLabs or any TTS, optional Brandfetch for brand palettes.

## How the skills work

Skills here are generic. They never assume your tools, look, language or format: each one reads your project's own instruction files first and asks you about anything those files do not answer. For `mirroring-reference-video`, a project can make this faster by documenting its design system, scaffold and render commands, voice tool, and where raw and private media go. For `narrated-shorts`, document your look and design system, voice tool, checkpoints and QA gates; the skill adds the beats table, transition, audio and feedback rules from the HyperFrames prompting docs. For `storyboard-to-video`, document your voice tool, fact-check sources and visual QA gate; it fills the gap between a storyboard and the beats table and defers the build to `narrated-shorts`. For `drafting-threads-overview`, document your Threads account and voice, disclosure rules and the style doc; it asks for the rest, then drafts and fills the composer without posting. For `cafe-review-video`, the browser must be signed in to TikTok (Creator Search Insights) and the workspace needs ffmpeg with vidstab, Pillow, Poppins and Noto Color Emoji; document your account, platforms and copy rules. For `tiktok-performance-diagnosis`, the browser must be signed in to the TikTok account (TikTok Studio and Creator Search Insights); document your niche, pillars and current hook rules so it can flag what its findings contradict. For `cafe-photo-carousel`, the workspace needs Python with Pillow and numpy, ffmpeg for video clips, and the TikTok Sans font; the browser must be signed in to TikTok (and Instagram) only when it has to research a new reference; document your face and privacy rules and where slides are saved. For `writing-platform-copy`, document your language and voice, banned phrases, link and affiliate rules, and where the copy file lives.

## License

MIT, see [LICENSE](LICENSE).
