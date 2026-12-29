---
name: gemini-image-prompting
description: 'Write image prompts and generate them in Gemini (Nano Banana) through Chrome, confirming the Google account first. Use for "generate in Gemini", "Gemini prompt" or story reference images.'
---

# Gemini image prompting

Write a strong image prompt, place it in Gemini as a draft, let the user review and submit it, then check the result and save it to Google Drive.

## Rules that always apply

1. **Confirm the account first.** Type nothing in Gemini until the user has confirmed which Google account to use in this session.
2. **Never submit without a yes for that prompt.** Default: Claude types the draft, the user reviews and submits. A yes for one prompt does not cover the next.
3. **One prompt at a time.** Check each image before drafting the next.
4. Never enter passwords or sign in for the user. If the account is signed out, ask them to sign in.

## Step 1: Confirm the account

1. Open a new tab in Claude in Chrome at `https://gemini.google.com/u/0/image`. The number in `/u/N/` depends on the browser's sign-in order, so never treat it as proof of the account.
2. Read the email from the "Google Account" button with `find`. The display name is not enough, because several accounts can share the same name.
3. Take a screenshot and note the plan, the image model and the mode.
4. Ask the user, and wait for the answer:
   > Gemini is open as **[email]** ([plan]), [image model], mode [mode]. Use this account?
5. If the project's instructions or the user name a usual account and another one is open, say so and try `/u/1/` or `/u/2/`, then read the email again.
6. If the user already named the account in this conversation, check that the open email matches it and continue. Ask again if it does not match.
7. Check the email again if the tab reloads, the address changes, or the user switches account.

## Step 2: Write the prompt

Use natural sentences, not keyword lists. Cover these in order:

1. Purpose and aspect ratio, for example "vertical 9:16 character reference image"
2. Subject with specific, visible details: age, build, hair, eyes, clothes, colors
3. Pose and expression
4. Framing and camera angle
5. Lighting and background
6. Rendering style and materials
7. Exclusions: "No text, no props, no other people."

Guidelines:
- Describe a style by its features. Do not name a studio, a living artist or an existing character. All characters are original.
- Put text that must appear in the image in quotation marks, and keep it short.
- For images that will feed a video tool, use a plain background, full body, empty hands and no temporary effects such as smoke. Anything in the reference can leak into every scene.

### Keeping a set consistent
- Use one Gemini chat for the whole set. Make the main character first; it sets the style.
- For the next images, start with: "Use the image of [X] above only as the reference for rendering style, lighting and level of detail. Do not include [X]."
- For a variation of a place, edit the existing image: "Keep everything else exactly the same."
- To fix one problem: "Keep everything identical. Only change [Y]."

Show a new or changed prompt in chat when the user has not seen it yet.

## Step 3: Place the draft

1. Check that Images is on, and set the aspect ratio from its menu.
2. Type the prompt as **one paragraph with no line breaks**. A line break can submit it.
3. Do not press Enter and do not click the send button.
4. Read the full text back from the field. The box shows only part of it, and typing gets cut off if the user clicks in the tab.
5. If it is incomplete, take a screenshot, then add only the missing part.
6. Report: "Draft is ready, not submitted", with the account, model, mode and aspect ratio, plus anything worth checking.

Submit only if the user clearly asks Claude to submit that prompt.

## Step 4: Check the image

When the user says it is generated, take a screenshot and check:
- It matches the prompt, and the full subject is in frame
- Hands, face, eyes and any text are correct
- The style matches the earlier images
- Which version is shown, for example 2 of 2

Say clearly whether to keep it or fix it. If it needs a fix, give one short edit prompt.

## Step 5: Save to Google Drive

Do this when the user wants the image saved.

1. Use the folder the user gave. For a new story, create a folder named after it in the parent folder that the project's instructions name, or ask which one to use. Check first that it does not exist yet.
2. Ask before downloading, unless the user already agreed in this conversation. Then use the image's menu > Download. The file goes to the browser's Downloads folder.
3. Request read-only access to Downloads if it is not connected. Pick the file by its download time, then stage it.
4. Open the image at full size and check it before uploading.
5. Upload it with a numbered name: `01-guest.jpg`, `02-host.jpg`. Confirm that the file size matches.
6. Keep a doc called `00 - Story and Prompts` in the folder with the story, all prompts, the Gemini chat link and a status table. Update the status after each image.
7. Never delete the user's files. Tell them the copy in Downloads can be removed.

## Continuing in a new session

Read `00 - Story and Prompts` in the story's Drive folder first, tell the user which image is next, then start again from Step 1. The account must be confirmed in every session.
