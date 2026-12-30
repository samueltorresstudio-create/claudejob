# Troubleshooting: Symptom → Cause → Fix

Every entry happened in a real build. Check here before inventing a diagnosis.

## Generation

| Symptom | Cause | Fix |
|---|---|---|
| Generator suggests a preset instead of generating | It pattern-matched your prompt to a house style | Decline it and retry with your literal prompt; your designed shot beats a house style |
| A real logo or brand mark appears in the generated image | AI slipped a trademark in | Fix with a cheap image edit before animating; never animate a trademarked frame |
| The transformation "looks like two separate videos" | The trajectory broke at the swap | One unbroken vector through the transition (same heading, position, speed), or better, choose a single-subject concept |
| The subject looks frozen or lifeless | The prompt over-stabilized it to protect the path | Lock the path, free the body: keep the trajectory rigid but demand natural motion on the subject and ambient life in the scene |
| A boundary crossing (into water, through glass) looks fake | The pass was too clean | Write the physical lens moment into the prompt: splash, droplets on the lens, a beat of blur |
| The hero product reads as a placeholder | Generic unbranded object at distance | Apply the brand mark via image editing before animating, or write the ending to land close enough that the design carries it |
| Three failed videos on one concept | Concept problem, not prompt problem | Stop iterating the prompt and pivot the concept; the laws predict which concepts land first-try |
| The shot is strong but the ending will not rest (the subject drifts back into motion near the end) | The model overshot the composed arrival and kept animating | Do not re-roll first. Trim the raw to the last steady frame and scrub-encode in one pass (recipe in `ffmpeg-recipes.md`); the page runs on progress, not seconds, so a shorter clip costs nothing |
| The chained journey glitches at a segment join | Segment encode parameters were not identical, or the motion vector broke between segments | Re-encode every segment with the exact same scrub command and re-concat; if the motion itself jumps, the next segment's prompt did not continue the previous heading and speed |
| A visible cut where two chained segments meet, even though the motion continues | Each generation re-imagines fine texture from its start frame, so a rest-to-rest join on specific texture (weave, grain, skin) shows as a cut | Next time, storyboard every seam into motion or a texture-refresh moment (the seam law in `prompt-laws.md`); for the chain you already have, use the crossfade join in `ffmpeg-recipes.md` |
| A job comes back flagged nsfw on an innocent abstract shot | The safety filter misread abstract sensory language (glowing forms, flowing liquid around a shape) | Ask the user whether the flagged attempt came out of their allowance; most tools do not count it. Then hand back the same start frame with the prompt rewritten in plain commercial product-photography words: name the product early, describe objects not sensations, keep the same shot design |
| The returned clip carries a watermark | The tool's free tier marks its output | Crop it inside the scrub encode (recipe in `ffmpeg-recipes.md`), and compose future shots clear of that corner. Never blur or paint over it; it shows in motion. If the mark is central or tiled, that tool is out for the hero and stays usable for supporting stills only |
| The clip is shorter than the journey needs | Free tiers cap clip length at four to eight seconds | Nothing is wrong. The page maps scroll to progress, not to seconds, so lengthen the hero's scroll distance in vh instead. Only chain when the journey needs more BEATS, never when it just needs more time |
| The footage stutters at exact intervals after encoding | The source ran at 24fps or a variable frame rate, so `-g 8` produced uneven keyframe spacing | Read the real frame rate with `ffprobe` and normalize with `-r 30` in the same scrub encode pass |
| The user's daily allowance ran out mid-chain | Free tiers ration by day | Expected, and it should have been said at Phase 4. Switch to their second tool for the remaining segments, or continue tomorrow. Use the gap: design, write, and build the whole page around a placeholder so they return to visible progress |

## The scrub hero

| Symptom | Cause | Fix |
|---|---|---|
| Scrubbing does nothing on the live site but works locally | Host lacks partial-download (Range) support, so seeks clamp to zero | Fetch the video as a Blob and play the object URL (see `scrub-pipeline.md`); works everywhere |
| Scroll feels choppy at the hero's top and bottom, worse in Chrome | Un-gated seeks piling up plus per-frame DOM writes | Seek gating and delta-gated writes (see `scrub-pipeline.md`) |
| Still choppy after gating and delta-gating | The video's keyframe interval is too long | Re-encode with `-g 8 -keyint_min 8` (see `ffmpeg-recipes.md`) |
| Scrubbing freezes permanently mid-scroll | The seek-busy flag deadlocked (a seek errored and never fired `seeked`) | Reset the flag and clear the pending target in the video's `error` handler; the deadlock-safe pattern is in `scrub-pipeline.md` |
| Phones download the video or poster they never show | Poster set in HTML, or the video load not behind the static-hero gate | Set the poster via JavaScript inside the same gated code path that loads the video |
| The static hero appears on desktop, or the video loads on phones | The five gate conditions differ between CSS and JS | Make the five media queries match EXACTLY in both (see `scrub-pipeline.md`) |
| The page is broken when the video fails to load | No error path | Hide the dead video over the poster background on `error`; the page must be complete without the video |
| Screenshots of the running site show the poster or a blank stage where the scrubbing video should be, but the site works in a real browser | The video's promoted compositor layer does not composite into embedded-browser screenshots | Verify scrub behavior through the DOM instead of pixels: probe the band `--k` variables, word opacities and transforms, and `currentTime` at several scroll positions, or watch it in a real browser window. A blank screenshot of a promoted layer is not a broken site |
| The page looks completely dead in the preview: poster never set, every caption band at opacity 0, the video never seeks, and the pane reports it is hidden | A hidden or non-displayed preview pane stops compositing, so `requestAnimationFrame` never fires. Everything in the scrub hero is driven by that loop, so the DOM freezes too. The DOM-probing advice in the row above cannot help here, because the DOM itself is frozen | Stop using the pane and drive the machine's own installed Chrome headlessly; the full recipe is right below this table |
| The hero goes blank (no poster, no captions) after rotating the device or resizing the window | JS decided static-versus-scrub once at load while the CSS gates stayed live | Arm and disarm the scrub from change listeners on all five gate queries; the live-gate pattern is in `scrub-pipeline.md` |
| Double-clicking `index.html` shows the still hero and the video never loads | Browsers block `fetch` on file:// URLs, so the Blob loader falls back by design | That state is the designed fallback and must look complete. For the full scrub preview, serve the folder with any one-liner (`npx http-server`, `python -m http.server`) and open localhost; the live host serves the scrub normally |

### The headless Chrome recipe (when the preview pane is dead)

When the preview pane itself is hidden or broken, verify through the machine's own installed Chrome instead, driven headlessly over the DevTools protocol (the remote-control channel every Chrome ships with). It needs no installs and no packages:

1. Launch Chrome with `--headless=new --disable-gpu --remote-debugging-port=9222 --user-data-dir=<a temp folder> --hide-scrollbars`.
2. From Node (version 22 and later ships a global WebSocket, so this takes zero dependencies): GET `http://127.0.0.1:9222/json/list`, take the target's `webSocketDebuggerUrl`, and connect to it.
3. Over that socket, drive the page with protocol commands: `Page.navigate`, `Page.captureScreenshot`, `Runtime.evaluate`, `Emulation.setDeviceMetricsOverride`, `Emulation.setTouchEmulationEnabled`, `Emulation.setEmulatedMedia`, `Network.setBlockedURLs`, and `Input.dispatchMouseEvent`.

Three gotchas:

- `Emulation.setTouchEmulationEnabled` rejects a `maxTouchPoints` of 0. Always send 5 and gate the behavior on the `enabled` flag instead.
- **Never take phone screenshots with the plain `--screenshot` flag and a narrow `--window-size`.** Chrome enforces a minimum window width (about 504 CSS px on Windows) and silently ignores anything smaller, while still writing an image at the size you asked for. The output looks like a phone screenshot and is really the left 390px of a 504px layout, with text cut mid-word at the right edge, and nothing reports the mismatch. Only `Emulation.setDeviceMetricsOverride` gives a true 390px viewport. Verify it once from inside the page (`innerWidth`) before trusting a single capture.
- Two traps in the same family. A full-page capture made by setting a very tall window makes every `100svh` section as tall as that window, so the hero swallows the whole page and what you captured is not the layout that exists. And in headless mode a scroll made from script is often not reflected in the captured frame, so move the view through the protocol rather than by scrolling and hoping.

Beyond rescue duty, this route makes the genuine self-test checks possible (real touch emulation, live media flips, URL blocking, real mouse presses); those are listed with the checklist in `scrub-pipeline.md`.

## The page

| Symptom | Cause | Fix |
|---|---|---|
| An entrance animation never plays, the element just appears | A later rule won the cascade over the animation's starting state | Prefix start and end states with the container class (`.card .part`, `.card.in .part`) and prove every entrance plays |
| Hovers on the 2nd and 3rd items of a staggered grid respond late even after the entrance finished | The cleanup rule that zeroes the stagger `transition-delay` has lower specificity than the nth-child delay rules it retires (`:nth-child` counts as a class), so it silently never applies | Make the cleanup selector match or beat the delay rules (repeat the nth-child in it) or put `!important` on the `0s` delay, then prove it by hovering the later siblings |
| A scroll-driven style stops responding after its entrance | `animation-fill-mode: forwards` overrides it forever | Entrance animation on the parent, dynamic style on a child |
| A background loop flashes or snaps when it starts | Positive animation delay | Negative delays (like `-1.2s`) so every loop is mid-cycle at first paint |
| Letter tails (g, y, p) are cut off | Masked or clipped text with zero breathing room | Em-based padding with matching negative margins on the mask (see `scrub-pipeline.md`) |
| A photo grid looks messy however the photos are ordered | Mixed aspect ratios and span rules with `grid-auto-flow: dense`, which leaves holes and ragged rows | One aspect ratio for every tile, no spans, no dense flow. The wide shot keeps its full framing in the opened viewer |
| On a phone one statistic grows to two lines while its neighbours stay on one | A big display face in a column about 100px wide fits a short value and not a longer one | Below about 620px stack the row: number left, label right, type size unchanged |
| The navigation bar is two rows tall on a phone, with a button label broken in half | A brand lockup with a tagline, plus a menu control, plus a call to action does not fit 375px | `white-space: nowrap` on buttons, hide the tagline below about 620px, drop the logo a size. Target one row, about 70px |
| Text a visitor is meant to read renders at 10 or 11px | A label size chosen at desktop zoom and never re-checked at the size a phone shows | Walk every text node, list anything whose computed `font-size` is under the floor in `scrub-pipeline.md`, and raise them together |
| The page can be dragged or shifted sideways | `overflow-x: hidden` alone, or a decoration poking past the edge | `overflow-x: clip` on BOTH `html` and `body`, `hidden` first as fallback |
| Hovers start snapping after a script runs | JavaScript overwrote `el.style.transition` | Toggle a class that declares the full combined transition instead |
| A mobile element sits off-screen with reduced motion on | Blanket `transform: none !important` wiped its positional transform | Re-apply positional transforms per breakpoint inside the reduced-motion block |
| A marquee shows a gap at the loop point | Track shorter than the widest supported screen | Duplicate items until each track exceeds about 2560px |
| Animations run while the tab is hidden or the section is off-screen | Free-running loops | Scope animation rules to a class an IntersectionObserver toggles; on `visibilitychange` toggle one body class with `body.paused *, body.paused *::before, body.paused *::after { animation-play-state: paused !important }`; rAF loops rest when converged |
| A pause written on a container never actually pauses the animations inside it | `animation-play-state` is not an inherited property, so a value set on a parent (or `inherit` on a nested rule) never reaches nested elements or pseudo-elements | The body-class pattern above; it hits every element and pseudo-element directly |

## Interaction and motion

| Symptom | Cause | Fix |
|---|---|---|
| The page scrolls at 30fps once the interactive sections exist | One rAF loop per component instead of one shared loop | Move every pointer-driven effect onto the single shared loop in `interaction-system.md`, and keep off-screen elements out of its active Sets |
| Scrolling is smooth until a section with many cards enters | `will-change` sprayed across every card exhausts compositor memory | `will-change` belongs only on elements that animate continuously (the cursor, the video). Remove it everywhere else |
| A magnetic element drifts and never settles at rest | The loop stopped writing while the values were mid-flight, or the return was animated in JS | Let CSS ease the return: the loop writes zero when the pointer leaves the radius, and a `transform` transition brings it home. Never animate the return in JavaScript |
| The custom cursor appears on a phone, or the caret vanishes in form fields | The cursor was built without the pointer gate, or `cursor:none` was applied globally | Build it behind `@media (hover:hover) and (pointer:fine)`, and restore `cursor:auto` on inputs, textareas, and contenteditable |
| The testimonial marquee shows a gap at the loop point | The track is shorter than the widest supported screen | Duplicate items until each track exceeds about 2560px, and mark the duplicates `aria-hidden="true"` |
| The marquee snaps into motion at first paint | Positive animation delay | Negative delay (like `-8s`) so it starts mid-cycle |
| A touch override does nothing, and the computed style shows the desktop value | `@media (hover:none)` and `@media (pointer:coarse)` carry no extra specificity, so any later rule of equal specificity beats them | Move every touch rule into one block at the END of the stylesheet, then confirm by reading the computed style, never the source |
| On a phone a photo gives no sign that it opens | The only affordance was a hover caption, which touch never triggers | Persist the small affordance (a plus badge) and keep the words for the opened state. See the touch layer in `interaction-system.md` |
| Thumbnails look cluttered on a phone after pinning the hover captions on | A two-line caption covers half of a 160px tile, and a wall of them reads as noise | Persist the badge, not the sentence. Short labels on large tiles can stay |
| Instruction text tells a phone visitor to use the mouse wheel or the arrow keys | The hint was written once, for the pointer the builder happened to be holding | Swap the string at init on `matchMedia('(hover: none)').matches` |
| An interactive moment works with the mouse but not by finger | Built on mouse events | Pointer events cover mouse, touch, and pen together. Never build on `mousedown`/`mousemove` alone |
| With reduced motion on, the testimonial wall is a frozen strip with cards cut off at the edges | A paused marquee was treated as the reduced-motion design | Build the static grid on purpose. Reduced motion gets the same page finished and still, not the moving version stopped mid-slide |
| Layout thrashing warnings, or a visible hitch on pointer move | `getBoundingClientRect` reads interleaved with style writes inside one frame | Batch every read before any write in the frame |
| Effects keep running after their section scrolls away | The IntersectionObserver adds to the active Sets but never removes | Remove on exit as well as add on entry, and toggle the class that scopes the animation rules |

## Security and privacy

Run `node templates/preflight.mjs <site folder>` first: it catches most of these before a browser is even opened. The standard is `security-privacy.md`.

| Symptom | Cause | Fix |
|---|---|---|
| The page stays blank or half-built after a small edit to the script in the `<head>` | The security policy allows that inline script by its sha256 hash, and the edit changed the hash | Recompute it (preflight prints it) and update all three places: the page's meta policy, `.htaccess` and `_headers` |
| A form stops sending once the security policy is in | The default policy has `form-action 'none'` on purpose | Set `form-action` to the real endpoint (`'self' https://formspree.io`), plus `connect-src` if the form posts with `fetch`, and name the form service in the privacy policy |
| The console shows a `style-src` violation on a legal or 404 page | Those pages run a stricter policy with no inline styles, and one element carries `style=""` | Move the rule into the stylesheet as a class |
| The console warns that `frame-ancestors` is ignored | It was put in the meta tag, where browsers ignore it | Keep `frame-ancestors` (and `upgrade-insecure-requests`) in the header files only |
| The "Cookie settings" dialog opens stuck in the top-left corner | The global `*{margin:0}` reset removed the `margin:auto` the browser uses to centre a modal `<dialog>` | `margin:auto` on the dialog's own class |
| Escape does not close the dialog in the app's preview browser | The key reaches the page, but the embedded browser never fires the native close | A `keydown` listener for Escape that calls the close function (already in `templates/consent.js`) |
| After "Show the map" the box stays empty in the preview pane's screenshots | The embedded browser does not paint third-party frames into its screenshots | Do not chase it. Prove it with the frame's `load` event, a resource entry for the map and zero policy violations, then ask the user to confirm the map in their own browser and say you could not see it painted |
| Opening the map address directly shows "The Google Maps Embed API must be used in an iframe" | That address only renders inside a frame | Normal. It confirms the address is right |
| The map needs two domains in `frame-src` and takes an extra hop | The old `maps.google.com/maps?...&output=embed` address answers with a 301 to `www.google.com/maps/embed` | Link the final `https://www.google.com/maps/embed?origin=mfe&pb=...` address and allow only `https://www.google.com` |
| On a phone the "Open in Google Maps" button covers the map card's checkbox | The card was absolutely positioned inside a fixed-height box, and its text wraps to more lines at 375px | Keep the card in the flow: the box a flex column, the gate `flex:1` with bottom padding for the button, the drawing absolute behind it |
| A legal page scrolls sideways on a phone | A table's `min-width` stretched the grid column, because grid items default to `min-width:auto` | `grid-template-columns:minmax(0,1fr)` on the grid, `min-width:0` on the article, and the table inside an `overflow-x:auto` wrapper |
| The "Cookie settings" button sits a few pixels off from the links next to it | Browsers give buttons default padding | `padding:0` on the button in the footer row |
| Returning visitors keep seeing the old hero video after it was re-encoded | Same file name plus a month of caching | `?v=N` on every reference (HTML, CSS `url()`, the JavaScript constants), and update the byte counts the loading ring uses |
| An outside link cited in a legal page never answers | The address is down or moved | Check every outside link with a real request before citing it; leave out what does not answer |
| A sentence on the page describes something that is no longer true ("the prices in our window") | A visual changed and the copy that described it did not | After any visual change, search the whole site for sentences about the thing that changed |

## Deploy

| Symptom | Cause | Fix |
|---|---|---|
| Live site shows a directory listing or 404 | The zip contains the project folder, not its contents | Re-zip with `index.html` at the zip's top level |
| The live site has no legal pages, no 404 page, or none of the security headers | The zip was made with only `index.html` and `assets/` | Zip every `.html` page plus `.htaccess` and `_headers` (the command is in Step 2 of `deploy.md`), then check the headers with `curl.exe -sI` |
| The security headers are missing on GitHub Pages | GitHub Pages reads neither `.htaccess` nor `_headers` | Only the meta policy applies there. Tell the user; Netlify, Cloudflare Pages or Hostinger serve the full set |
| Images look soft on the live site but sharp locally | The host resizes and recompresses images server-side | Upload larger and cleaner (about 1920px wide, one high-quality pass) so the host's pass is the only lossy step |
| Link previews show no image or the wrong URL | og tags still carry the placeholder | Patch `og:image` and `og:url` with the live absolute URL at the `<!-- DEPLOY STEP -->` comment, re-zip, re-deploy |
| The live site still shows the old version after a re-deploy | Cache | Hard-refresh, or verify against a string you know changed |
| Raw videos or review files appear on the live site | They were inside the deploy folder when it was zipped | Keep raws and review copies OUTSIDE the deploy folder, always |
| Preflight suddenly says the inline script hash is not in the policy, though nobody touched the script | A script on Windows rewrote the HTML with CRLF line endings, which changes the script's bytes and so its sha256 | Write files with `newline='
'` (Python) or the editor tool, then convert any CRLF back to LF and re-run preflight |
| The share image, a headline or the whole page renders in italics | The two variable font files (upright and italic) were saved under each other's names | Check `font-style` next to each `src` in the Google Fonts CSS before naming the files; bump the `?v=` after fixing |
| Special characters turn to gibberish after a scripted find-and-replace (arrows and ordinal marks become mojibake) | A shell command read the UTF-8 file with the wrong default encoding and wrote the damage back | Never patch site files with plain shell read and write: use the editor tool for the og patch and any text change, or read and write with explicit UTF-8. Recovery if it already happened: read the damaged file as UTF-8, encode that text to Windows-1252 bytes, decode those bytes as UTF-8, save as UTF-8, verify the characters, redeploy |

## Setup

| Symptom | Cause | Fix |
|---|---|---|
| Hostinger tools missing after adding the connector, or the sign-in page never opens | A freshly added local connector sometimes loads only on the next app start | Close Claude Code completely, reopen, return to the same chat, and trigger the sign-in again |
| The site looks frozen or broken in the app's side preview pane | The built-in pane struggles with scroll-video pages | Open the localhost link in a real web browser; that is the true preview |
| The Hostinger connector command fails on Windows | `npx` instead of `npx.cmd` | Windows uses `claude mcp add hostinger -- npx.cmd -y hostinger-api-mcp` |
| The Hostinger sign-in seems to go nowhere | The authorization opened in a different browser than the user normally uses | Warn them in advance and have them check their other browsers |
| The user says a setup step is done but the next step fails | "Done" was taken as verification | It never is; re-check the system yourself after every step before advancing |
| Claude skips the setup checklist and jumps straight to brand or design questions | The skill zip was never extracted and fully read (common when the zip was dragged into the chat: the project folder stays empty and the skill's files never entered the conversation) | Extract the zip into the project workspace, read SKILL.md and every reference top to bottom, and restart at Phase 1. The checklist message is always the first thing the user sees |
| Claude asks the user to connect or pay for a generation service | Another installed website skill's workflow bled into this one | This skill never uses a paid generator. The user writes nothing and connects nothing for images or video: you write prompts, they run them free, they send the files back. Re-read Phase 6 and continue |
| Every hosting call hangs during a long session and a browser sign-in tab keeps opening | The hosting connector lost its signed-in state mid-session, so every call silently waits on a fresh sign-in | Complete the sign-in once in the tab that opens. If the popup misbehaves, one full app restart plus one sign-in fixes it cleanly. Files and the live site are never affected |

| The localhost link stops working while the user is still looking | The app stops the preview server after a while without activity | Start it again with `preview_start` using the name from `.claude/launch.json` and give the link again |
| A Python script fails with `No module named 'requests'` | It was started with `python -I`, which ignores the user's installed packages | Run `python script.py` normally |
| A shell one-liner cannot find `/c/Users/...` from Python, or a heredoc dies on quotes or backslashes | Git Bash paths are not Windows paths, and quotes break heredocs | Write the script to a file with the Write tool, use `C:\Users\...` paths inside it, run it |
| The map still shows the old Google listing after the business renamed itself | The embed was a search by name | Embed by listing id: `https://www.google.com/maps?cid=<cid>&output=embed` and check the pin name in the browser |
| An image was swapped on disk but the browser still shows the old one | Same file name, long cache | Bump `?v=N` on the `<img>`, on the gallery list in `main.js` and on `main.js` itself |
| A headline reads twice in `textContent` ("BienvenidosBienvenidos") | The split-words animation keeps a visually hidden copy for screen readers | Normal; check visible text with a screenshot |
| A screenshot right after `scrollIntoView` shows the previous section | Pinned and chaptered sections settle for about a second | Wait 1.5 to 2 s, then screenshot. A script that sets `location` or calls `reload()` cuts itself off: navigate in one call and measure in the next |
| A hue mask for the wall also repaints eye whites and lip gloss | The mask was not limited to the connected area that touches the image edge | Keep only that component, only in the wall strip; never use `grabCut` on blond hair (`ai-images.md`) |
| A generated image shows a spa (candles, wood, plants) instead of the business's room | No reference photos were passed | Add 2 real photos of the room as `image_urls` and state the props to keep and the clichés to avoid |
| The user attached the same video three times | One file was sent repeatedly | Compare md5; look in the WhatsApp Desktop transfers folder for the other one |

**The two-hang rule (the subsystem rule, for any tool):** a second consecutive hang on the same tool or subsystem means it is down. Stop retrying, name it out loud, and restart. Never make a third call into a hung subsystem. This is different from a slow render: a job that reports progress is working, however long it takes; a call that hangs with no response at all is the one this rule covers.
