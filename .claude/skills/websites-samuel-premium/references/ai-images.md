# Images with an image API (only when the user offers one)

The skill's default stays the same: it does not generate the hero video, and it never asks the user to connect or pay for a generator. But real business sites also need covers, gallery photos and portraits, and the Nuovolaser build showed what happens when the user **offers their own image API key** (APIMart, `gpt-image-2.5-sunburst`): the stills get much better, quickly. So when, and only when, the user hands you a key or asks for it, you may generate **stills** (service covers, gallery images, a retouched portrait) following this file. Never video, never a person presented as someone they are not.

For model choice and prompt dialects use the `crear-imagen` skill if it is installed. This file is what that skill does not know: how to do it safely and well on a **real business's** site.

## 1. The key

- The user pastes the key in chat. Write it to a temp file **in the scratchpad folder**, read it from there in the script, and **delete the file when the batch is done** (`rm -f .../.k`). Never put it in the project folder, the zip, a memory file, a log or a chat reply.
- Tell the user once, in one line, that the key was seen in the chat and that rotating it afterwards is a good idea. At the end of each batch say it is deleted from the computer.
- Windows: run scripts with plain `python script.py` (not `python -I`, which hides the user-installed `requests`). Put the script in a file; a heredoc with quotes or backslashes in paths breaks. Inside a Python file use Windows paths (`C:\...`); a `/c/...` path only works in the shell.

## 2. The call (APIMart)

1. Upload each reference photo: `POST https://api.apimart.ai/v1/uploads/images` (multipart `file`), returns a `url` (kept 72 hours). Base64 inside the generation call is no longer accepted.
2. `POST /v1/images/generations` with `model`, `prompt`, `size` (`"4:3"`, `"4:5"`), `resolution:"2k"`, `quality:"high"`, `n`, `output_format:"png"`, `moderation:"low"`, and `image_urls:[...]` for edits or reference-guided images. It returns a `task_id`.
3. Poll `GET /v1/tasks/<task_id>` every 5 s until `status` is `completed` (image URL in `data.result.images[0].url[0]`) or `failed`. Run the shots of a batch in parallel (4 to 5 threads).
4. Two generations failed moderation on a robe and bare skin: rephrase (robe and forearm, "clinic tunic") and keep `moderation:"low"`. Retry once automatically, then rewrite the prompt.

## 3. Make it the business's own room (the biggest quality jump)

Generic spa images (candles, wood, plants, warm lamps) are exactly what the user rejects when the real room is a bright white cabin. So:

- Pass **2 real photos of the room** as `image_urls` (a wide shot and a detail with the real props) and say in the prompt: "Image 1 and Image 2 are the real treatment room and the exact ground truth for the setting: keep the white wardrobe, the cube shelf, the couch with its paper roll and grey towel, the green goggles and the yellow lilies. Do not turn it into a spa: no candles, no wood, no plants, no warm lamps."
- Dress staff as the business does (for Nuovolaser, a fitted black tunic) and keep staff **faces out of frame or turned away** in shots meant to look like the team.
- Close-ups of a face or an eye (lash lifts, brows) need no room reference; say skin texture, pores, vellus hair and "no mascara, no extensions" so it reads real.

## 4. Real people: only with permission, only as the same person

A real owner or staff photo can be edited for the site **only when the user says they have that person's permission** (ask once if it is not clear). The photo goes to a third-party service, so say so in one line.

- Upload the real photo as `image_urls[0]` and write: "Image 1 is the exact ground truth for the woman's identity: keep her face exactly the same ... Change only her clothes, pose, background and light." Name the features to keep (eyes, brows, nose, lips and lipstick, face shape, skin tone, hair colour and length). Ask for a calm, true-to-life expression, natural skin texture, no slimming.
- Make **two variants**, then crop both faces at the same scale next to the original and look. Judge **likeness first** (does the owner recognise herself?), polish second. AI tends to sharpen eyes and narrow faces a little: tell the user so and offer the local-retouch fallback.
- Show the user the original and both variants in **one contact sheet** and let them pick ("la del medio"). Keep the loser and the original out of the deploy folder.
- **Local-retouch fallback (no third party):** OpenCV. Crop to a clean head-and-shoulders, hide anything that is not professional (a hand, a neckline), recolour the wall to the site's cream with a hue mask (never `grabCut` on hair: it eats it), very light bilateral smoothing kept off eyes, brows and lips, mild lift and warmth, a soft fade into the backdrop for hard corners. Over-smoothing and gamma fog make her look fake: stay light.
- Never generate a person from nothing and present them as the team or as a client with results (checklist items 23 and 24 stand).

## 5. Quality control: look before you keep

- Always make **more than you need** (6 for 4 slots) and drop the weak ones. Real misses on Nuovolaser: a lash lift where the curl barely showed; lashes that were not lifted at all.
- Put the batch on one **contact sheet** and look. Then **zoom crops** on hands, eyes, teeth, jewellery and any text. Re-roll with a sharper prompt ("the lift must be clearly visible: both lash lines sweep strongly upward in a high even C-curl").
- A before/after or "result" claim is never made with a generated image. Generated stills are mood and process images, labelled `(imágenes ilustrativas)` in the gallery caption and noted in the footer and the terms page (checklist item 26).

## 6. Where files go

- Originals (PNG, 2K) in `review/ai-originals/<topic>/`; the replaced images in `review/old-assets/<topic>/`; both **outside** the deploy folder.
- Site copies: WebP, quality ~80, 1200x900 for cards, 1400x1050 for gallery, one `?v=N` bump on every swap and a new alt text that describes the new picture.
- Never take pictures from other websites, even when asked "search the web and take the best ones": they belong to someone, and they are usually another centre's results. Offer your own generated stills, the owner's photos, or properly licensed stock (Pexels and similar, noted in a code comment). Stock people should still not be presented as the centre's clients.
