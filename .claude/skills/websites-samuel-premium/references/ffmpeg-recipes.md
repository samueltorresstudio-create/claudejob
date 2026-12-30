# ffmpeg Recipes

Exact commands for every processing step. These parameters are proven defaults; the keyframe interval in particular is the difference between smooth and stuttering scrub.

## Folder discipline

First, the project folder itself: create a named folder for the site (the brand's name works well) at a location agreed with the user, with `index.html` and `assets/` inside, and tell the user where it lives. Raw generations and review copies live OUTSIDE that deploy folder (for example in `review/` beside the project folder, or one level up). Only processed files go into `assets/`. Nothing in the deploy folder that should not ship, ever.

## The scrub encode (the one that matters most)

Re-encode the approved raw video with a short keyframe interval, or scrubbing will stutter because the browser can only seek precisely to keyframes:

```
ffmpeg -i raw.mp4 -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

- `-g 8 -keyint_min 8`: a keyframe every 8 frames, so every scroll position seeks cleanly.
- `-crf 18`: visually clean quality.
- `-movflags +faststart`: the metadata moves to the front so playback and Blob use start immediately.
- `-an`: strip audio; a scrub video never needs it.
- Target roughly 4 to 8 MB for a 6-second 1080p clip. If it lands far above that, raise `-crf` toward 20 to 22 and re-check quality.

### The compression fork by footage type

Footage splits into two families, and they compress in opposite ways:

**Busy detail masks artifacts.** Footage that fills the frame with busy detail (particles, full-frame fabric or texture) hides compression artifacts inside the detail, so crf can push hard. Busy full-frame detail tolerates crf 25 to 26 with a downscale to about 1700px wide (`-vf scale=1728:-2`); starting points, not targets. Full-frame texture is the densest footage of all and may need a narrower width or a higher crf still.

**Smooth gradients are the opposite.** They band instead of masking (banding is visible stair-steps across what should be a smooth color ramp). Push crf hard on a gradient-heavy clip and the calm frames break first, so check the calm gradient frames specifically.

**The method is always the same:** start from the starting points above, step ONE variable at a time (crf first, then width), and eyeball the worst frames by scrubbing, not by pausing. Artifacts that survive a freeze-frame vanish in motion on busy footage. Budget size roughly in proportion to duration: a 6-second clip wants roughly a third the size of an 18-second master. Add a downscale before ever sacrificing keyframe density, and keep every other scrub flag identical (`-preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an`).

## The tail trim (when the gate feedback is "end it earlier")

The cheapest ending fix is not a re-roll. When a shot is strong until the subject drifts back into motion near the end, cut the raw at the last steady frame. The page maps scroll to progress, not to seconds, so a shorter clip costs nothing anywhere else. Extract candidate frames around the target second, pick the one that rests best (margins, face, composition), then trim and scrub-encode in one pass:

```
ffmpeg -i raw.mp4 -t 4.3 -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

Re-derive the poster and ending frame afterward, and re-verify the new ending with the header mocked over it, because the trimmed frame is now the page's resting composition. Only ask the user to spend another generation when no steady frame exists at all.

## Free-footage handling (run this before the scrub encode)

Footage from a free tier arrives less predictable than a paid render: sometimes 720p, sometimes an odd frame rate, sometimes with a corner watermark. All three are handled here, for free, before anything else happens.

### Read what you actually got, first

```
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames,duration -of default=nw=1 raw.mp4
```

Never assume the resolution or the frame rate from what the tool's page promised. Encode from what the file actually is.

**Never upscale.** A clean 720p scrub behind a scrim, read at scrub speed, looks better than a stretched 1080p one, and the upscale only makes the download bigger. Keep the native resolution and let the encode do its job.

**Normalize an odd frame rate** to 30fps in the same pass as the scrub encode by adding `-r 30`. A 24fps or variable-frame-rate source with `-g 8` produces uneven keyframe spacing, which is felt as stutter at exactly the moments the scrub is meant to feel smooth.

### The watermark crop

A corner mark can usually be cropped away, because the hero is displayed with `object-fit: cover` and the frame is already being cropped on most screens. Crop it inside the scrub encode rather than as a separate pass, so there is only ever one re-encode.

Cropping the bottom 10 percent of a 1280x720 source, then keeping the dimensions even:

```
ffmpeg -i raw.mp4 -vf "crop=iw:ih*0.90:0:0,scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

Change the crop expression to match where the mark sits: `crop=iw:ih*0.90:0:ih*0.10` takes it off the top instead, and `crop=iw*0.92:ih:0:0` takes a right-hand strip. Verify by extracting a frame from the OUTPUT, not by trusting the numbers.

Then re-derive the poster and ending frame, and re-run law 4's ending check with the header mocked over the cropped frame. The crop moved the composition, so the previous approval no longer describes what ships.

Never blur or paint over a watermark. It shows in motion every time.

### Slowing a clip down

When the motion is right but too fast for the journey, slow it rather than regenerating. The page runs on scroll progress, so a longer clip changes nothing else:

```
ffmpeg -i raw.mp4 -vf "setpts=1.5*PTS,minterpolate=fps=30:mi_mode=mci" -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

`setpts=1.5*PTS` makes it half again as long. `minterpolate` invents the in-between frames so it stays smooth instead of juddering; it is slow to encode, so expect a wait on a longer clip. Drop the `minterpolate` filter for a stretch factor under about 1.25, where plain frame duplication is invisible anyway.

## The ending-rest check (objective, one command)

Whether the ending truly rests does not have to be a judgment call. Measure the motion per frame: difference each frame against the previous one and read the average brightness of the difference, which is a motion curve:

```
ffmpeg -i raw.mp4 -vf "tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -f null -
```

Each frame prints a `YAVG` line; higher means more changed since the last frame. Read the tail of the curve: an arrival rises and falls back near its starting level; a drift stays high to the end. One command replaces the eyeball, and it decides whether the tail trim above is needed at all.

## Poster (first frame) and ending frame

```
ffmpeg -i assets/hero-scrub.mp4 -frames:v 1 -q:v 2 assets/hero-poster.jpg
ffmpeg -sseof -0.1 -i assets/hero-scrub.mp4 -update 1 -frames:v 1 -q:v 2 assets/hero-ending.jpg
```

The ending frame is a free, perfectly on-brand design asset. Reuse it in a lower section.

## Frame extraction for inspection (before the video gate)

Pull start, middle, and end frames from the RAW video and look at them yourself: anatomy, transitions, whether the ending truly rests. For a 6-second clip:

```
ffmpeg -ss 0 -i raw.mp4 -frames:v 1 -q:v 2 review/frame-start.jpg
ffmpeg -ss 3 -i raw.mp4 -frames:v 1 -q:v 2 review/frame-mid.jpg
ffmpeg -sseof -0.1 -i raw.mp4 -update 1 -frames:v 1 -q:v 2 review/frame-end.jpg
```

## The chaining frame grab (full quality, never review quality)

The frame that becomes the next segment's `start_image` must be a full-quality PNG. The `-q:v 2` review jpgs above are for your eyes only; chaining from one bakes compression into every later segment:

```
ffmpeg -sseof -0.1 -i seg.mp4 -update 1 -frames:v 1 -q:v 1 final.png
```

This PNG is what you hand back to the user as the next segment's start image, together with that segment's prompt, in one message. The handoff rules are in `prompt-laws.md`.

## Segment concat (Tier 2 chained journeys)

**Preferred: concat the raws and encode exactly once.** Feed the RAW segments into a single filter and apply the scrub encode one time to the joined result. One encode means the joins cannot mismatch, because there is nothing to match:

```
ffmpeg -i seg1-raw.mp4 -i seg2-raw.mp4 -i seg3-raw.mp4 -filter_complex "[0:v][1:v][2:v]concat=n=3:v=1:a=0[v]" -map "[v]" -c:v libx264 -crf 25 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

(The `-crf 25` here shows the busy-footage value; the crf comes from the compression fork, and 18 is the normal starting point.)

Set `-crf` from the compression fork above: 18 as the normal starting point, harder values (plus a downscale) for busy particle or texture footage, gentler for gradient-heavy footage.

**Fallback when the raws are unavailable:** encode every segment with IDENTICAL parameters (the scrub encode above: same codec, resolution, frame rate, pixel format, `-g 8`), then concatenate losslessly with the concat demuxer:

`concat-list.txt`:
```
file 'seg1-scrub.mp4'
file 'seg2-scrub.mp4'
file 'seg3-scrub.mp4'
```

```
ffmpeg -f concat -safe 0 -i concat-list.txt -c copy assets/hero-scrub.mp4
```

If a demuxer join glitches on playback, the segments' parameters were not truly identical: re-run the scrub encode on each segment from its raw source with the exact same command, then concat again. Do not paper over a glitchy join by re-encoding the concatenated file at lower quality. And if you still have the raws, use the single-encode path instead; it makes this whole failure mode impossible.

## The crossfade rescue (when a chained join shows)

When an already-generated chain shows a visible cut at a join even though the motion continues (usually texture re-imagined at the seam; the seam law is in `prompt-laws.md`), replace the hard concat with a short crossfade per join using `xfade`. A quarter second is the proven starting point. A scrolling visitor reads it as the surface shifting, not as a cut.

The offset is the first input's length minus the fade length. Two 6-second segments with a 0.25-second fade:

```
ffmpeg -i seg1-raw.mp4 -i seg2-raw.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.25:offset=5.75[v]" -map "[v]" -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

For three segments, chain the xfades. Each later offset is the joined length so far minus the fade (6 + 6 - 0.25 - 0.25 = 11.5):

```
ffmpeg -i seg1-raw.mp4 -i seg2-raw.mp4 -i seg3-raw.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.25:offset=5.75[a];[a][2:v]xfade=transition=fade:duration=0.25:offset=11.5[v]" -map "[v]" -c:v libx264 -crf 18 -preset slow -g 8 -keyint_min 8 -pix_fmt yuv420p -movflags +faststart -an assets/hero-scrub.mp4
```

Set `-crf` and any downscale from the compression fork above. This is still a single encode, so the joins cannot mismatch. Each fade trims the total by its length; the page never notices, because everything runs on progress, not seconds. Verify by scrubbing back and forth across each join, not by watching at speed. A scrub site is read at scrub speed, and that is where a seam either shows or disappears.

## The mobile hero loop (portrait crop)

The phone version of the hero plays instead of scrubbing, so it needs none of the dense keyframes the scrub encode demands, and it needs the subject re-framed for a tall screen. Pick the column of the frame that carries the subject, which is the same place the static hero's `background-position` points at, and cut a 9:16 from it. From a 1280x720 source, keeping the action centred at 58 percent of the width:

```bash
ffmpeg -i hero-scrub.mp4 -vf "crop=405:720:540:0,scale=608:1080:flags=lanczos" -an \
  -c:v libx264 -profile:v main -pix_fmt yuv420p -crf 30 -preset slow \
  -movflags +faststart hero-mobile.mp4
```

`crop=W:H:X:Y` takes a 405x720 window starting 540px from the left (centre at 742, which is 58 percent of 1280). Compute X as `round(width * position) - 405/2` and move it until the subject sits where you want it. Check the result before shipping it: extract three frames across the clip and look at them.

```bash
ffmpeg -i hero-mobile.mp4 -vf "select='eq(n\,0)+eq(n\,120)+eq(n\,239)',scale=300:-2,tile=3x1:padding=6" \
  -frames:v 1 mobile-check.jpg
```

Expect roughly a tenth of the scrub file's weight: a 5.7 MB scrub lands near 600 KB at 608x1080. If it comes out much larger, the source is busier than it looks and CRF 32 is still fine for a background loop. Never reuse the scrub encode here: its keyframe density exists for seeking, costs several megabytes, and buys a looping video nothing at all.

## Videos the owner sends (WhatsApp clips)

Phones and WhatsApp deliver heavy files (27 MB for a minute). Re-encode every one before it goes near the site:

```
ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of default=nw=1 in.mp4
ffmpeg -i in.mp4 -vf "scale='min(1280,iw)':-2" -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k out.mp4
```

For a vertical 9:16 clip scale to 720 wide (`scale=720:-2`). `+faststart` lets it play before it finishes loading. Aim for about 5 MB per minute. Pull a poster at a good second (`ffmpeg -ss 3 -i out.mp4 -frames:v 1 -vf scale=1280:-2 poster.png`), save it as WebP and look at it (no half-closed eyes, no blur).

- Check the real length with ffprobe for the duration chip, and that the sound works with no clipped start.
- If the user attaches the same video several times, compare `md5` before assuming they differ. The second one may sit in the WhatsApp Desktop transfers folder (`AppData\Local\Packages\5319275A.WhatsAppDesktop_*\LocalState\sessions\<id>\transfers\<week>\`) under the same file name and a different hash.
- Keep the originals in `review/videos-originales/`, outside the deploy folder.

## Web still sizing

Resize supporting stills to about 1920px wide with ONE clean compression pass. Many hosts recompress images server-side, so upload large and clean and let the host's pass be the only lossy step (videos pass through hosts untouched):

```
ffmpeg -i raw-still.png -vf scale=1920:-2 -q:v 2 assets/section-name.jpg
```

`-q:v 2` is near-transparent JPEG quality. `-2` keeps the height even, which some encoders require. Screenshots and other sharp-edged UI imagery stay PNG or lossless WebP; the JPEG pass is for photographic stills.

## Verify after every encode

Play or frame-extract the output before using it. A silent encode failure caught now is free; caught after deploy it is a re-deploy.
