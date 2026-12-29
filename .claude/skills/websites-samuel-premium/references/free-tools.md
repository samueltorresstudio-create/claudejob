# Free Tools: The Generation Landscape

The user runs every generation. Your job is to point them at the right tool for the shot, ask for the right settings, and design inside the limits so the limits never show in the finished site.

**Every number in this file is a starting point with a shelf life.** Free tiers change monthly: allowances move, watermark policies flip, models get replaced. Treat this as the shape of the landscape, not a price list. When a number matters to a decision, check the tool's own page or ask the user what their account actually shows today. Never quote an allowance to a user as fact without checking, and never let a stale number here talk you out of a tool that has since improved.

## What actually matters for this skill

Most "best free AI video" comparisons rank on things this build does not care about. Rank on these four instead, in order:

1. **Watermark-free output.** A logo burned into the hero of a site that is supposed to look like it cost thousands is the single most damaging limitation on the list. It is also the one with a real workaround, below.
2. **Image-to-video from an uploaded start frame.** The whole method depends on it: the start frame is composed first, inspected, then animated. A tool that only does text-to-video cannot run this pipeline, and cannot chain at all.
3. **Clip length.** Longer clips mean fewer segments for the same journey, and every segment is a generation plus a seam.
4. **Resolution.** It matters least. The scrub encode compresses hard, the footage sits behind a scrim, and it is read at scrub speed. Clean 720p behind a good scrim beats soft 1080p every time. Never let resolution outrank a watermark in the decision.

Frame rate and audio do not matter at all here. The scrub encode strips audio, and the page runs on scroll progress, not seconds.

## The landscape, as of writing

**The watermark-free group.** Start here, always.

| Tool | Free allowance | Length | Resolution | Notes |
|---|---|---|---|---|
| Veo (Google) | about 3 per day | up to 8s | 1080p | No watermark, the longest free clip, and the highest ceiling. The default recommendation. |
| Adobe Firefly | daily generations, resets | 5s increments | varies | No watermark and trained on licensed content, which matters for a real business site. |
| Hailuo (MiniMax) | about 5 clean per day, plus unlimited watermarked | 5 to 6s | 720p | The clean daily allowance makes it a strong second tool when the first runs dry. |
| Stable Video Diffusion | unlimited, own hardware | up to 6s | 720p | Only worth it if the user already runs local models. Never send a beginner here. |

**The watermarked group.** Usable with the crop plan below, and worth reaching for when the first group's allowance is spent.

| Tool | Free allowance | Length | Resolution | Watermark |
|---|---|---|---|---|
| Kling | about 6 per day | 5s | 720p | Small mark, lower right |
| Sora (OpenAI) | roughly 8 per month | up to 10s | 720p | Small corner mark |
| Pika | about 30 credits per week | 4 to 5s | 720p | Small logo |
| Luma Dream Machine | about 30 per month | 5s | 720p | Yes |
| Runway | 125 credits, one time only | up to 10s | 720p | Small mark |
| PixVerse | 60 to sign up, about 30 per day | 5 to 8s | sub-HD | Tier dependent |

Runway's one-time grant is the trap on this list: it does not renew, so five generations is the entire free lifetime of that account. Never build a chained journey on it.

**How to recommend.** Veo first for the hero, because watermark-free plus eight seconds plus 1080p wins on all four criteria that matter. Hailuo or Kling as the second tool for when the day's allowance is spent, which is what makes a chained journey possible inside one day. If the user already uses something, that is the answer: a tool they know beats a marginally better tool they have to learn.

## The watermark crop (the rescue that makes the second group usable)

A corner watermark is not fatal here, because the hero video is displayed with `object-fit: cover` in a full-viewport stage. The frame is already being cropped on most screens.

Turn that accident into a plan:

1. **Decide it before the shot is written.** If the tool marks the lower right, compose the shot with its action lane and its resting subject clear of the bottom eighth of the frame, and say so in the prompt's negative-space line. Law 7 already composes for the layout; this is one more thing the composition serves.
2. **Crop it in the scrub encode**, not as a separate pass. The recipe is in `ffmpeg-recipes.md`. Cropping 8 to 10 percent off the bottom, then re-scaling to an even width and height, costs one line in the existing command and no quality beyond what the encode already does.
3. **Verify the ending frame after the crop**, with the header mocked over it, at a wide window and a short one. The crop moved the composition, so law 4's ending check has to be re-run on the cropped frame, not the original.

**When cropping will not save it:** a mark placed centrally, a large or animated mark, or a diagonal tiled watermark across the whole frame. Those tools are out for the hero. They can still generate supporting stills for sections where the image sits inside a card with its own crop.

Never blur, smear, or paint over a watermark. It always shows in motion, and on a site meant to look expensive it is worse than the watermark was.

## Working inside a rationed allowance

The single biggest difference from a paid pipeline: attempts are capped per day, not per wallet. That changes three things.

**The storyboard gate carries more weight.** One approval before the user spends the day's generations beats three re-rolls tomorrow. Say that plainly at the gate so the user understands why you are asking before they run anything.

**Free fixes come before re-rolls, every time.** Before recommending the user spend another generation, check whether ffmpeg already solves it:

| Problem | The free fix |
|---|---|
| The ending will not rest | Tail trim to the last steady frame |
| A watermark in the corner | The crop above |
| Framing slightly off | Crop and re-scale |
| The motion feels too fast | Slow the clip down; the page runs on progress, not seconds |
| A soft or noisy render | Encode settings, not a new generation |
| The clip is too short for its band | Lengthen the hero's scroll distance in vh |

That last one is worth internalizing: because the page maps scroll to progress rather than to seconds, clip duration and scroll duration are completely independent. A four-second clip can carry a 400vh hero perfectly well. Never spend a generation chasing a longer clip when the fix is a number in the CSS.

**Spread a chain across days or tools, and say so up front.** A three-segment journey on a three-per-day allowance is a two-day build, or a one-day build across two tools. Tell the user that at Phase 4 when the tier is chosen, not at Phase 6 when they run out. And use the waiting well: the whole page can be designed, written, and built around a placeholder while the footage arrives.

**Two accounts is not the answer.** Do not suggest the user create extra accounts to farm allowances. It breaks the terms of most of these services, and the honest path costs one extra day.

## Free images

The hero start frame and the supporting stills need image generation, and the free landscape here is far more generous than video: several tools offer watermark-free output with daily allowances, and any of the major ones is fine for this pipeline. What matters is not which tool, but three settings:

- **16:9 and the highest resolution the free tier gives** for the start frame, since it becomes frame one of the motion.
- **Watermark-free**, same reasoning as the video. Most free image tiers already are.
- **The same tool for the whole set**, so the supporting stills share a look with each other. Switching tools mid-set is a visible inconsistency, and one asymmetric section reads as a hole.

If the user has a real product photo, it beats every generated frame available on any tier. Ask for it before recommending any tool.

## Free stock, when generation is the wrong answer

Not every image on the page should be generated. For textures, backgrounds, and generic supporting imagery, a free stock library gives higher quality with zero allowance spent, and the licenses are clear for commercial use. Reach for stock when the image is atmosphere rather than the brand's own subject, and generate when the image has to be this brand's specific world.

The same applies to sound, if the site's proof section needs any: free music libraries with clear commercial licenses exist and cost nothing. Never use music the user cannot prove they are allowed to use on a business site.

## What to tell the user, and when

At Phase 1, four lines: you write the prompts, they run them in a free tool, they drop the files back, you do the rest. Then the tool question.

At Phase 6, with each prompt: the settings that matter in their tool, and what to bring back. Never a lecture about tiers.

The one thing worth saying out loud once, early: the free path costs them attempts, not quality. The engineering, the design, and the page around the footage are identical either way, and that is where most of the perceived value of the finished site actually lives.
