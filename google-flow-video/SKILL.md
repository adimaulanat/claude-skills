---
name: google-flow-video
description: 'Make a multi-clip animated story video in Google Flow with the same characters, voices and set from first clip to last. Use for "Google Flow", "Flow prompt", "Flow clip" or checking a Flow take.'
---

# Google Flow story video

Turn a story and a set of approved reference images into short clips in Google Flow, then into one video where the characters look and sound the same from beginning to end.

It assumes you already have the story and the images. To make the images, use `gemini-image-prompting`.

## Rules that always apply

1. **Lock before you generate.** Fill in the consistency sheet below, voices included, before the first clip. Most wasted credits come from locking something too late.
2. **Never submit without a yes for that prompt.** Default: Claude types the draft, the user reviews and submits. State the price with every draft.
3. **One clip at a time.** Check each take before drafting the next clip.
4. **Claude can't hear audio.** Say so, and ask the user to check voices, lip sync, unwanted music and extra talking on every take.
5. Never enter passwords or sign in for the user. Confirm which Google account to use before typing anything.

## What must stay the same from beginning to end

Keep this sheet in the story doc and copy from it into every prompt. Do not retype it from memory or reword it between clips.

| Lock | How to hold it |
|---|---|
| Style | The same style opening, word for word, in every prompt |
| Faces, hair, clothes | The same approved image of each character, attached to every clip they appear in |
| Features a character does not have | Written down too, such as "no glasses". Flow can copy a feature from one character to another |
| Height and build | State it in every shared shot: "the HOST, who is much shorter than the GUEST" |
| Voice | One Flow voice per speaking character, attached and named in every clip where they speak, starting with the first |
| Names | The same capitalized labels in every prompt: GUEST, HOST |
| Set | The same image of each location. State what stays closed, empty or hidden until its reveal |
| Props | One image per prop, how many there are, and its state in each clip: burnt, clean, in whose hand |
| Camera | "Single continuous shot, locked camera", unless the story needs a move |
| Sound | "Natural ambient sound, no music, no subtitles". Add music in the edit |
| Settings | Same model, aspect ratio and resolution. Only the length changes |

**Carry the state across cuts.** For each clip, write how it starts and how it ends: who holds what, who stands where, what is open. The next clip must start from that state. If a character receives a small grey scrubber in one clip, the next prompt says "a small grey scrubber".

### Choosing voices

Do this before the first clip with dialogue. Without an attached voice, Flow invents a new one for each clip, and a description such as "a calm older woman" does not fix it.

1. In the prompt box, choose **+ > Voices**. Voices need an Omni Flash model in Ingredients mode.
2. Suggest three or four voices from their descriptions. The user previews them with a real line from the script under **Sample dialogue** and picks one.
3. Write the name on the sheet. Two voices in one prompt work.
4. Name them in the prompt: "The GUEST speaks only with the [voice] voice. The HOST speaks only with the [voice] voice."
5. Ask for "quietly, in his normal speaking voice" instead of a whisper, which can make the voice sound like someone else.

## Step 1: Set up the project

1. Make one Flow project per story, with collections for **Characters**, **Locations**, **Props** and **Clips**.
2. Add the approved images under numbered names: `01-guest`, `02-host`, `03-porch`. If there is no file picker, copy the full-size image and paste it into the prompt box, then rename it in the library and clear the box.
3. Settings: Video, Ingredients, the story's aspect ratio, one video per prompt, 360p for tests.
4. Read the credit balance and tell the user roughly what all clips will cost, with one retake each.

Start with the clip that carries the main joke or the hardest action. If it can't work, you find out before paying for the rest.

## Step 2: Choose the length

Use the shortest length that fits the scene plus about a second to trim at each end. **Try to stay at 10 seconds or less.** Longer clips cost more per second, and their upscale is not free.

Omni 1.2 Flash, checked December 2026. Prices change, so trust the one Flow shows:

| Length | 360p | 720p | Upscale from 360p |
|---|---|---|---|
| 4s | 4 credits | 12 | free |
| 8s | 8 | 24 | free |
| 10s | 10 | 30 | free |
| 15s | 20 | 60 | 5 |

- Clips over 10 seconds and upscaling need a paid plan.
- Hover over the submit arrow, without clicking, to see the real price. This works for edits too.
- Set the length again for every clip. Flow keeps the last one used.

Sources: [Flow credits](https://support.google.com/flow/answer/16526234), [models and features](https://support.google.com/flow/answer/16352836), [creating videos](https://support.google.com/flow/answer/16353334).

## Step 3: Write the prompt

Always in this order:

1. **Style opening**, unchanged in every clip:
   > High-end 3D animated family film style, smooth fluid motion, expressive faces, playful squash and stretch, warm cinematic lighting. Single continuous shot, locked camera. Keep faces, clothes and set identical to the reference images. Natural ambient sound, no music, no subtitles.

   Change the first sentence to suit the story, once, before the first clip. Describe a style by its features, and do not name a studio, an artist or an existing character.
2. **What each image is**, in the order attached: "Image1 is the porch, Image2 the GUEST, Image3 the HOST, who is much shorter than the GUEST."
3. **Who is there and who speaks:** "The GUEST and the HOST are the only characters." Then the voice sentences.
4. **Framing**, and what must stay visible, closed or empty: "Wide shot, both heads well below the sign. The whole sign stays readable. The cupboard stays closed."
5. **Timed beats** that cover the full length, with each spoken line in quotes and given its own time.

Example of the part after the style opening, for a 10-second clip:

> Image1 is the porch, Image2 the GUEST, Image3 the HOST, who is much shorter than the GUEST. The GUEST and the HOST are the only characters. The GUEST does not speak. The HOST speaks only with the [voice] voice and wears no glasses. Wide shot: they stand facing each other, both heads well below the sign, and the whole sign stays readable. 0-3s: the HOST holds out a small grey scrubber. 3-6s: she slaps it into his open palm and lets go: "You're cleaning." His fingers close around it. 6-10s: he keeps holding the scrubber and stares at it, his shoulders drooping. Her hand is now empty.

Type it as **one paragraph with no line breaks**, because a line break can submit it. Read the full text back, and check the attached images, their order, the voices, length, resolution and price. Then report "Draft is ready, not submitted".

## What to watch out for

| What goes wrong | What to write or do |
|---|---|
| An off-screen person appears because the prompt mentions them or their voice | Leave them out completely. Have the visible character pause in silence, make the line as a separate short clip, and add its sound in the edit |
| Extra people appear | "[Names] are the only characters" |
| A handed-over object jumps back to the giver | Say who lets go, whose fingers close around it, who keeps holding it, and whose hand is empty |
| A joke about not looking is lost | Say where the eyes are: "she catches it while her eyes stay on the cupboard" |
| A head covers a sign | Wide shot, heads well below the sign, whole sign readable |
| A character turns their back and hides the action | Say which way they and the prop face: "the inside of the pan faces the camera" |
| A later surprise is visible early | "The green cupboard stays closed" in every earlier clip |
| A character gains glasses or another feature | State its absence, and check close to the end of the clip, where it can appear late |
| Extra objects appear, such as a second sink | State the count: "there is only one pan" |
| The opening is slow | "from the first frame", "quickly", or trim it in the edit |
| Fine surface detail or a reflection fails | Expect it. Let the acting carry the joke, and do not spend retakes on it |

## Step 4: Check the take

Look at stills about every second, and zoom in on faces and hands. Compare with the reference images **and with the clips already approved**, not only with the prompt:

- Faces, hair, clothes, glasses, heights
- The set, sign spelling, number of props, and no extra people
- The start and end state match the clips before and after
- Each beat happens, and the joke is readable without sound

Then give the user exact things to listen for: each line from the right character, the same voice as in earlier clips, no music, no extra words.

Say clearly **keep**, **keep and fix in the edit**, or **retake**. Name small flaws, but do not recommend a retake for something viewers won't notice.

### Fixing a take

1. **Free fixes first.** Trim it, or combine two takes: the picture from one and the sound from another. This works best when the line is the same and the face is small.
2. **Then a new take** with the prompt fixed. Change only the sentences that failed and show the user which ones. A new take is a new performance, so good parts may change too.
3. **Use Flow's edit with care.** In our one test, removing a person cost as much as a new take and changed nothing. Extend is only for a scene that got cut off.

Keep every usable take in Clips. The rejected one often has the picture or the line you need later.

## Step 5: Rough cut, then upscale

1. Download the approved takes at the original size, which is free.
2. Join them in story order. Trim slow starts, even out the volume between clips, and place off-screen lines a little quieter.
3. Ask the user to watch the whole cut **with sound**. Voices that seemed fine alone can turn out different side by side.
4. Upscale only the takes used in the approved cut. Do not generate them again at 720p, because the performance will change. Google lists 1080p, but the download menu may offer only 720p, so check it.
5. Replace the 360p files with the upscaled ones, using the same cut times.

## Continuing in a new session

Keep a status table in the story doc: clip, chosen take, trim times, voices, open problems. Read it and the consistency sheet first, and tell the user which clip is next.
