# The Interaction System

The scrub hero is the opening. This file is the standard for everything after it: a page that moves, answers the pointer, and rewards scrolling, all the way to the footer. A site where the hero is cinematic and the rest is stacked static cards reads as a demo with a nice video on top. This is what makes it read as a site that cost thousands.

Everything here obeys the same engineering floor as the hero: `transform` and `opacity` only, one shared animation loop, delta-gated DOM writes, work that stops when it leaves the screen, and reduced motion honored completely.

## The budget (read this before building any of it)

More motion is not more expensive-looking. Past a point it is the opposite, and the page starts to read as a template demo with every effect switched on.

Spend the budget like this, per page:

- **One signature interaction.** The thing a visitor would describe to someone else. It gets the boldness.
- **Three to five reactive elements.** Controls and cards that answer the pointer. Quiet individually, felt together.
- **One living element per section**, at whisper level, four seconds or slower.
- **One page-wide environment layer.** Grain, drift, or a soft glow behind everything.
- **Everything else eases and nothing snaps.** That is the floor, not a feature.

The test for any effect you are considering: if it were removed, would the page be meaningfully worse? If the honest answer is "nobody would notice," it is spending attention it did not earn. Cut it and give that attention to the signature.

Two hard rules that protect the budget:

- **Never stack two attention-grabbing effects in one viewport.** A magnetic button inside a tilting card inside a parallax section is three things fighting for the same eye. Pick one per screenful.
- **Loud goes where the money is.** The call to action, the signature moment, the settle. Everything else stays quiet so those read.

## The cursor system

A custom cursor is the fastest way a page announces it was designed, and the fastest way it announces it was overdone. The version that works is quiet: a small dot that tracks exactly, and a ring that lags behind and reacts to what is under it.

**The three rules that keep it from being a mistake:**

1. **Fine pointers only.** Build it behind `@media (hover: hover) and (pointer: fine)`. On touch it never initializes and the native cursor is never hidden. A phone visitor with a hidden cursor and a floating dot is a broken page.
2. **Never hide the real cursor over text inputs.** Restore `cursor: auto` on inputs, textareas, and anything with a text caret. Losing the caret is a real usability cost for a decorative win.
3. **It is one element, not one per state.** State is a class on the same element, so there is nothing to synchronize.

```html
<div class="cur" aria-hidden="true"><i class="cur-dot"></i><i class="cur-ring"></i></div>
```

```css
.cur{position:fixed;left:0;top:0;z-index:9999;pointer-events:none;display:none}
@media (hover:hover) and (pointer:fine){
  .cur{display:block}
  html.cur-on,html.cur-on *{cursor:none}
  html.cur-on input,html.cur-on textarea,html.cur-on [contenteditable]{cursor:auto}
}
.cur-dot,.cur-ring{position:absolute;border-radius:50%;left:0;top:0;
  transform:translate3d(var(--x,0),var(--y,0),0) translate(-50%,-50%) scale(var(--s,1));
  will-change:transform}
.cur-dot{width:6px;height:6px;background:var(--accent);
  transition:opacity .2s var(--ease)}
.cur-ring{width:34px;height:34px;border:1px solid var(--accent-muted);
  transition:width .3s var(--ease),height .3s var(--ease),
             border-color .3s var(--ease),opacity .3s var(--ease)}
/* states, all on the same element */
.cur.is-link .cur-ring{width:56px;height:56px;border-color:var(--accent)}
.cur.is-link .cur-dot{opacity:0}
.cur.is-text .cur-ring{width:3px;height:26px;border-radius:2px;
  background:var(--accent-muted);border-color:transparent}
.cur.is-hidden .cur-ring,.cur.is-hidden .cur-dot{opacity:0}
```

The ring lags with the same lerp the hero uses, so the whole page shares one feel. Drive it from the shared loop below, never its own.

**State by delegation, not by listener-per-element.** One `pointerover` handler on the document reads `closest()` and sets the class. Elements opt in with a data attribute, so new sections get cursor states for free:

```js
document.addEventListener('pointerover', e => {
  const t = e.target.closest('[data-cur]');
  cur.className = 'cur' + (t ? ' is-' + t.dataset.cur : '');
});
```

`data-cur="link"` on buttons and links, `data-cur="text"` over long-form copy, `data-cur="hidden"` over the video stage where the ring would fight the footage.

## One shared pointer loop (the architecture rule)

Every pointer-reactive effect on the page (cursor, magnets, tilt, spotlight, parallax) reads from ONE stored pointer position and updates inside ONE rAF loop that rests when nothing is moving. One loop per effect is the single most common reason a beautiful page scrolls at 30fps.

```js
const P = {x:innerWidth/2, y:innerHeight/2, tx:innerWidth/2, ty:innerHeight/2};
let pRaf = null, idle = 0;

addEventListener('pointermove', e => {
  P.tx = e.clientX; P.ty = e.clientY;
  idle = 0;
  if (pRaf === null) pRaf = requestAnimationFrame(pTick);
}, {passive:true});

function pTick(){
  const k = 0.18;
  P.x += (P.tx - P.x) * k;
  P.y += (P.ty - P.y) * k;

  cur.style.setProperty('--x', P.tx + 'px');   // dot tracks exactly
  cur.style.setProperty('--y', P.ty + 'px');
  ring.style.setProperty('--x', P.x + 'px');   // ring lags
  ring.style.setProperty('--y', P.y + 'px');

  for (const el of activeMagnets) updateMagnet(el);   // only ones on screen
  for (const el of activeTilts) updateTilt(el);

  const settled = Math.abs(P.tx - P.x) < 0.1 && Math.abs(P.ty - P.y) < 0.1;
  if (settled && ++idle > 30) { pRaf = null; return; }   // rest after ~half a second still
  pRaf = requestAnimationFrame(pTick);
}
```

`activeMagnets` and `activeTilts` are Sets an IntersectionObserver adds to and removes from, so off-screen elements cost nothing at all.

## Reactive controls

**Magnetic buttons.** The button leans toward the pointer inside a radius, and the label leans slightly further, which is what sells it. Reserve this for the primary call to action and at most one or two others. Every button being magnetic is noise.

```js
function updateMagnet(el){
  const r = el.getBoundingClientRect();
  const cx = r.left + r.width/2, cy = r.top + r.height/2;
  const dx = P.tx - cx, dy = P.ty - cy;
  const dist = Math.hypot(dx, dy);
  const reach = Math.max(r.width, r.height) * 1.15;
  const pull = dist > reach ? 0 : (1 - dist/reach) * 0.34;
  const x = (dx*pull).toFixed(2), y = (dy*pull).toFixed(2);
  if (el._mx === x && el._my === y) return;          // delta gate
  el._mx = x; el._my = y;
  el.style.setProperty('--mx', x + 'px');
  el.style.setProperty('--my', y + 'px');
}
```

```css
.magnet{transform:translate3d(var(--mx,0),var(--my,0),0);
  transition:transform .45s var(--ease-out)}
.magnet .label{transform:translate3d(calc(var(--mx,0)*.35),calc(var(--my,0)*.35),0);
  transition:transform .55s var(--ease-out)}
```

The transition is what makes release feel elastic: the loop stops writing when the pointer leaves the radius, the values go to zero, and CSS eases it home. Never animate the return in JS.

**Tilt cards.** A card rotates a few degrees toward the pointer, with a highlight that moves across it. Keep the rotation small: 6 degrees reads as premium, 15 reads as a toy.

```js
function updateTilt(el){
  const r = el.getBoundingClientRect();
  const px = (P.tx - r.left)/r.width, py = (P.ty - r.top)/r.height;
  if (px < 0 || px > 1 || py < 0 || py > 1){ el.style.setProperty('--tilt',0); return }
  el.style.setProperty('--tilt', 1);
  el.style.setProperty('--rx', ((0.5 - py) * 6).toFixed(2) + 'deg');
  el.style.setProperty('--ry', ((px - 0.5) * 6).toFixed(2) + 'deg');
  el.style.setProperty('--gx', (px*100).toFixed(1) + '%');
  el.style.setProperty('--gy', (py*100).toFixed(1) + '%');
}
```

```css
.tilt{transform:perspective(900px) rotateX(var(--rx,0)) rotateY(var(--ry,0));
  transition:transform .5s var(--ease-out);transform-style:preserve-3d}
.tilt::after{content:"";position:absolute;inset:0;pointer-events:none;
  opacity:calc(var(--tilt,0)*.5);transition:opacity .4s var(--ease);
  background:radial-gradient(320px circle at var(--gx,50%) var(--gy,50%),
             var(--accent-muted),transparent 62%)}
```

**The spotlight.** A soft glow that follows the pointer inside one section, revealing texture in the background. The cheapest way to make a quiet section feel alive, and it costs one CSS gradient. Same `--gx`/`--gy` variables, set on the section instead of the card.

**Every reactive control still works without a pointer.** Focus states carry the same visual weight as hover, and the magnet's resting state is the real design. A keyboard visitor should never feel they got the plain version.

## Scroll-linked section transitions

Sections should not simply appear. They should arrive, and the arrival should be tied to where the visitor is, not to a one-shot trigger.

**The reveal, as the floor.** An IntersectionObserver adds `.in`, children arrive in sequence with 60 to 150ms stagger steps. Entrance start and end states are prefixed with the container class (`.card .part`, `.card.in .part`) so they win the cascade, and the stagger delays get retired after the entrance so later hovers do not lag. Both traps are documented in `scrub-pipeline.md`; they bite here too.

**Scroll-linked, above the floor.** For the two or three sections that carry the story, drive the motion off the section's own scroll progress instead of a single trigger, so the visitor's scroll is the timeline. One helper serves every one of them:

```js
// progress 0..1 as the element travels through the viewport
function progOf(el){
  const r = el.getBoundingClientRect();
  return Math.min(1, Math.max(0, 1 - (r.bottom / (innerHeight + r.height))));
}
```

Write it to a custom property (`--p`) on the section, delta-gated at 0.005, from the same scroll handler the hero uses. Then CSS does the rest, and the effects compose without any more JavaScript:

- A headline that drifts up slower than the page: `transform: translateY(calc(var(--p) * -40px))`.
- A background image that scales gently across the section: `transform: scale(calc(1 + var(--p) * 0.08))`.
- A divider line that draws itself: `stroke-dashoffset: calc(var(--len) * (1 - var(--p)))`.
- A number that counts as it enters, written by the same loop at 10Hz and only on change.
- A word that changes color as the section crosses the middle of the screen.

**Prefer real scroll-linked animation where the browser supports it.** `animation-timeline: view()` does all of the above on the compositor with no JavaScript at all. Use it as a progressive enhancement inside `@supports (animation-timeline: view())`, and keep the JS path as the fallback. Never ship only the modern path.

**The sticky chapter.** One section that pins while its content changes underneath is the strongest structural move available below the hero, and it echoes the hero's own mechanic so the page feels like one idea. Use it once, for the section that carries the most story. Twice reads as a gimmick.

## The proof wall (reviews that move)

Testimonials are where most sites go flat: three grey boxes with quote marks. This is the section that most rewards the effort, because it is where a visitor decides whether to believe the rest.

**The structure.** Two lanes of quote cards drifting horizontally in opposite directions, at different speeds. Slow: a full pass takes 40 seconds or more. Motion here is atmosphere, not a carousel.

**The five rules that make it work rather than annoy:**

1. **It pauses on hover, and on focus within.** A moving thing a visitor cannot read is worse than a static one.
2. **The track is duplicated until it exceeds about 2560px** so the loop has no visible gap on wide screens. Duplicated cards are `aria-hidden="true"`.
3. **Cards react individually.** A quiet lift and a border that catches the accent on hover, so the wall is alive at two scales: the drift and the card.
4. **Real names and real specifics** in the copy. "Cut our quoting time in half" beats "Amazing service, highly recommend." Vague praise reads as invented, whether it is or not.
5. **It stops completely when off-screen and on hidden tabs**, through the same body-class pause pattern the rest of the page uses.

```css
.lane{display:flex;gap:20px;width:max-content;
  animation:drift 46s linear infinite;animation-delay:-8s}
.lane.rev{animation-direction:reverse;animation-duration:58s}
.wall:hover .lane,.wall:focus-within .lane{animation-play-state:paused}
@keyframes drift{to{transform:translate3d(-50%,0,0)}}
.quote{transition:transform .4s var(--ease-out),border-color .4s var(--ease)}
.quote:hover{transform:translateY(-6px)}
```

The negative `animation-delay` is what stops the wall from snapping into motion at first paint; it starts mid-cycle. `translate3d(-50%,0,0)` with the track duplicated exactly once is what makes the loop seamless.

A stronger variant when the section deserves the boldness: give each card a scroll-linked vertical offset so the two lanes also breathe as the visitor scrolls past. Same `--p` pattern, opposite signs per lane.

## Interactive moments

The old standard was one per site. On this bar, plan **one signature and two supporting**, and put them where a visitor's attention naturally dips: after the hero settles, in the middle of the explanation, and just before the call to action.

**The signature.** On-theme, performed, and it enacts the brand's one idea. The shape that has worked repeatedly is a press-and-hold: progress builds while the visitor holds, releasing early eases it back down rather than snapping to zero, and completing it lights up the section's content in sequence so the action earns something real. A press-and-hold that lets a scent settle. A press-and-hold that pulls a thread and stitches a seam closed. The hold is an example, not a law: any interaction works if it enacts the idea.

**The supporting two** are smaller and cost less attention. Proven shapes:

- **A before and after the visitor drags.** Unbeatable when the product changes something visible. A divider the visitor moves, with a keyboard-accessible range input underneath doing the real work.
- **A choice that changes the page.** Two or three options that reveal genuinely different content, not just a highlight. If picking an option changes nothing real, it is a decoration pretending to be a control.
- **A thing that responds to being touched.** Hover a material sample and it lights; hover a step and its line draws. Small, immediate, honest.

**Every interactive moment ships with all four of these or it does not ship:**

- A visible focus state and full keyboard operation. A hold works with Space or Enter held; a drag works with arrow keys on a real range input.
- A reduced-motion path that gives the finished state immediately, with no performance required.
- An honest resting state that reads as designed, not as broken or waiting.
- A touch path. Pointer events cover mouse and touch together; never build on mouse events alone.

## Ambient life

- **The environment layer.** One fixed layer behind everything: grain, a slow drift, or a soft glow in the footage's world, cycling at 60 seconds or longer. This is what makes scrolling feel like moving through a place rather than past stacked sections. It is a single element and it is cheap.
- **One living element per section**, at whisper level after its entrance. Four seconds or slower. Give looping animations negative delays so they are mid-cycle at first paint.
- **Self-drawing SVG.** Lines, motifs, and dividers you draw by hand, revealed with `stroke-dashoffset` driven by the section's `--p`. Draw them yourself; never reach for an icon set.
- **Counters and readouts** throttled to about 10Hz and written only when the string changes.
- **Text that responds.** A link whose underline draws from the left, a heading whose accent word shifts as it enters. Small, everywhere, never loud.

## Performance rules (non-negotiable)

- **`transform` and `opacity` only.** For a glow, put the shadow on a pseudo-element at full strength and animate its opacity. Never animate `filter`, `box-shadow`, `width`, `height`, `top`, or `left`.
- **One rAF loop for pointer work, one scroll handler for scroll work.** Both rest when idle. Never a loop per component.
- **`will-change` is a scalpel.** Put it only on elements that actually animate continuously (the cursor, the video). On a dozen cards it exhausts memory and makes the page slower, which is the opposite of the intent.
- **Everything off-screen costs zero.** IntersectionObserver adds and removes elements from the active Sets and toggles the class that scopes animation rules. Hidden tabs pause everything through `body.paused *, body.paused *::before, body.paused *::after { animation-play-state: paused !important }` on `visibilitychange`.
- **Delta-gate every write.** Compare against a cached value and touch the DOM only on change. This applies to custom properties too.
- **Read then write.** Batch all `getBoundingClientRect` reads before any style writes inside a frame. Interleaving them forces layout on every element.
- **Measure it.** A frame-rate trace while scrolling the finished page is part of the self-test, not an optional extra. If scrolling drops below 60fps on the build machine, cut effects until it does not.

## Reduced motion, completely

Reduced motion is not a smaller version of the page. It is the same page, finished and still.

- Kill animations and transitions on elements and on `::before`/`::after`, zero every `transition-delay`, and show every choreographed element in its final state.
- The cursor system never initializes. The native cursor is never hidden.
- Magnets, tilt, spotlight, and parallax never arm. The shared pointer loop never starts.
- The proof wall stops moving and becomes a readable static grid, not a frozen strip with cards cut off at the edges. Build that layout on purpose; a paused marquee is not a design.
- Interactive moments show their completed state; nothing requires a hold or a drag.
- Re-apply positional transforms per breakpoint. A blanket `transform: none !important` can throw a mobile-positioned element off screen.
- **Honor it live, in both directions.** Listen for the media query's change event: on a flip in, pin everything to its final state and stop the drives; on a flip back out, re-arm through the same gate function, resetting caches so the scroll drives own their elements again. Re-arming the hero while leaving the rest of the page pinned is the half-fix that looks done and is not.

## The touch layer (the half of the audience the hover states never reach)

Everything above this line is built on a pointer that hovers. Most visitors will never have one. The touch layer is not a degraded copy of the desktop page: it is the same page with its affordances re-stated in a language a finger speaks, and it is where a cinematic build most often falls apart unnoticed, because the person building it is holding a mouse.

**The cascade trap that makes all of this fail silently.** Touch overrides are written as `@media (hover: none)` and `@media (pointer: coarse)` blocks, and they carry no extra specificity. Drop one next to the component it corrects, in the middle of the stylesheet, and every later rule of equal specificity beats it: the caption you meant to reveal stays at `opacity: 0`, and nothing in the console says so. **Put the touch rules at the END of the stylesheet, as one section, and the problem disappears for every component at once.** Prove it the way you prove entrances: read the computed style of one element per rule, never the source.

**Restate every hover affordance as a persistent one, then decide which are worth their space.** A caption that fades in over a photo on hover is invisible on a phone, so a finger sees an image with no hint that it opens. The fix is not to pin every hover state on: on a 160px thumbnail a two-line caption covers half the picture, and a wall of them reads as clutter, the exact opposite of the calm the desktop version has. Persist the small affordance that says this does something (a plus badge, a corner mark) and move the words to where there is room for them, which is the opened state. On larger tiles with short labels, persist the label too. The question is per element and always the same: at this tile size, does the text earn the picture it covers?

**Pointer-aware copy.** Instruction text that names a mouse is wrong on a phone and reads as a page built for somebody else. "Mouse wheel, arrows, or swipe" becomes "Swipe to move between photos" when `matchMedia('(hover: none)').matches`. One line at init, and the hint stops lying.

**A finger needs 44px, and the elements that fail are never the buttons.** The call to action is always big enough. What fails the audit is the footer link at 24px, the logo lockup at 38px, the filter chip at 40px. Sweep every `a`, `button`, `input`, `select`, and `summary` for a rendered height under 44px and fix them inside `@media (pointer: coarse)` with `min-height` plus `display: inline-flex`, which leaves the desktop layout untouched.

**The navigation bar breaks first, and it is the first thing a visitor sees.** At 375px a brand lockup with a tagline, plus a menu control, plus a call to action does not fit, and the browser resolves it by wrapping words: a two-line call-to-action pill, a tagline split across two rows, a 99px tall bar eating the hero. Fix it structurally instead of shrinking type to the floor. `white-space: nowrap` on every button, because a call to action must never break a word. Hide the tagline below about 620px, drop the logo one size, tighten the gaps. The target is one line, about 70px tall.

**Display numbers do not fit narrow columns.** A statistics row is three big serif numbers side by side, and it is the most reliable thing to break on a phone: "4,8" fits a 100px column and "10 to 20:00" does not. It wraps, that one statistic becomes two lines, and the row stops reading as a row. Below about 620px turn the row into stacked lines, number on the left and label on the right. The type keeps its size, the design keeps its confidence, and nothing wraps.

## Order is a feature: how a gallery reads as organized

A grid of photos is the section most likely to look, in the user's own words, messy. The cause is nearly always the same mistake, made with good intentions.

**Uniform tiles beat a clever mosaic.** Mixed aspect ratios and span rules (`grid-column: span 2` on the panorama, `grid-row: span 2` on the portrait) plus `grid-auto-flow: dense` produce ragged rows, holes where nothing fits, and a last row that trails off. It feels disorganized because it is: the eye looks for a rhythm and finds none. One aspect ratio for every tile, no spans, no dense flow, and the same photos become clean rows that line up, with the wide shot's full framing waiting in the opened view where it can actually be seen. Prove it numerically: read every tile's rendered box, confirm a single unique size, then count tiles per row.

**A filter row is what makes a large set feel small.** Chips carrying their own counts (Todas 12, Antes y despues 4) turn twelve photos into four deliberate choices, and they tell the visitor what the set holds before scrolling it. Keep the filtered state honest everywhere it shows: with a filter on, the opened viewer walks only the visible items and its counter reads 01 / 4, never 01 / 12.

**One viewer, many groups.** Every photo on the page opens in the same component, and each collection declares itself with a data attribute. Adding a section later costs a group name and nothing else. The thumbnail strip inside the viewer is what turns a lightbox into a way to browse; it hides itself when a group holds one photo.

**A sections panel is worth more than a nav row.** Ten or more sections do not fit a horizontal bar, and hiding them behind a plain list wastes the one moment a visitor is deliberately looking for what the page contains. A full panel with the sections numbered, each with a one-line description and a thumbnail that previews it on hover or focus, turns navigation into a contents page. Keep the numbering honest: inserting a section later means renumbering every kicker and every panel entry after it, and re-alternating whatever background rhythm those sections carry.

## The interaction checklist (run it in Phase 9)

1. Every interactive element operated with a real pointer: press, hold, release early, drag past the edge, leave mid-gesture. Nothing sticks, nothing snaps.
2. Every interactive element operated with the keyboard alone, from the top of the page. Every one reachable, every one visibly focused, every one operable.
3. Touch emulation on: the cursor system absent, the native cursor intact, every hold and drag working by finger.
4. Touch emulation on again, for the layer that only exists there: read the COMPUTED style of one element per touch rule and confirm the block at the end of the stylesheet actually won. Then check that every affordance a hover reveals has a persistent counterpart, that no instruction text names a mouse, and that no thumbnail is buried under a caption it does not need.
5. The navigation bar and the statistics row at 375px: every label on one line, the bar on one row, nothing wrapped.
6. A frame-rate trace while scrolling the whole page top to bottom. 60fps, and no long tasks over 50ms.
7. Reduced motion on: nothing moves, the proof wall is a readable grid, every interactive moment shows its finished state. Then flip it ON mid-session and confirm the page pins rather than half-freezing.
8. Hidden tab: every animation paused, confirmed in a performance trace, including pseudo-elements.
9. Off-screen sections: confirm their loops are not running, by checking the active Sets or by trace.
10. Every hover state has a matching focus state of the same visual weight.
11. The proof wall at 2560px wide: no gap at the loop point.
12. The magnetic elements after a fast pointer exit: they return smoothly and settle exactly at rest, with no drift.
13. The budget audit, last: count the attention-grabbing effects per viewport. More than one in any screenful is a cut, not a discussion.


## Lettering in 3D (learned on Nuovolaser)

Users ask for "the name in 3D, moving with the mouse" and for section titles that look 3D and italic rather than flat. Three proven pieces, all cheap:

- **The brand name in 3D, from the real logo.** Stack the logo's own silhouette: 12 layers that are the logo PNG/WebP used as a CSS `mask` over a solid color, each pushed back with `translateZ(-i * 1.5px)` and shaded from the accent to a dark brown, a front layer with a metallic gradient, a soft blurred shadow layer behind, and a sheen layer whose radial highlight follows the pointer. The stack sits in a `perspective` box and rotates toward the smoothed pointer (`rotateY` up to about 26deg, `rotateX` up to 16deg). On touch it sways on a slow CSS loop instead. Build the layers in JS and keep a flat `<img>` of the logo inside as the no-JS fallback. Because it is the real logo, it is on-brand by construction; never retype a script logo in a font.
- **Headlines whose relief follows the pointer.** One `--relief` text-shadow token built from `calc(var(--sx) * Npx) calc(var(--sy) * Npx)` steps. The pointer loop writes `--sx/--sy` on the root once per frame, only when they change, so every visible headline extrudes away from the cursor as if the cursor were the light. Pair a strong variable serif (weight about 600) with its italic for the second line.
- **Pinned reveals for 3D objects taller than half the screen** (a book that opens, a box that unfolds). Reserve scroll (`height: 100vh + 110vh`), make the stage `position: sticky`, scale it down just enough to fit short laptops, drive the animation from the pin's progress, and when it finishes, release it (remove the pin, set the scale back to 1, correct `scrollY` by the height change). A scaled 3D layer rasterizes soft, so anything people read or type into must end at scale 1. Pages that turn: `transform: rotateY(f * -180deg) translateZ(z)` in that order, so the stacking flips as the page turns and the last page turned lies on top.

The cursor: two colors at most, taken from the brand (for example red and black), never a cycling rainbow. A rainbow cursor is the first thing users ask to remove.

## A calm phone (learned on Nuovolaser)

The 3D relief and the big italic titles that look great with a mouse tire the eyes on a phone. When the user says the mobile "reventa los ojos", do this pass at `max-width: 760px`, in one CSS block at the end named so it is easy to find:

- Cut the text-shadow relief to a whisper (a quarter of the desktop offset), and no pointer-driven relief on touch.
- Titles smaller (`clamp(1.7rem, 7.5vw, 2.3rem)`), body text at 16px with a 1.6 line height, no text under 12px anywhere (measure it), lead paragraphs one step smaller than on desktop.
- More air, fewer moving things: shorter reveal distances, no parallax drift on text, tilt off, one idea per screen.
- Stack the two-column blocks and give each card the full width; keep the sticky call to action; test 375px and 390px by measurement (overflow, smallest font, tap targets), not by eye.

## No count badges on cards

Do not put "4 fotos", "8 fotos" or similar count badges on gallery cards or tiles. The user removed them as clutter. Say what the click shows in the link line instead ("Ver cómo queda", "Ver los trabajos reales") and let the gallery's own "1 / 4" counter do the counting once it is open.

## Videos on the page (click to play)

For promo clips the owner sends (a tour of the centre, a treatment). The standard that worked:

- A `<figure class="vid">` with a `<button class="vid-frame">` holding only a **poster image** (`loading="lazy"`, real `width` and `height`), a round play button with a soft pulse ring and the duration (`0:25`). **Nothing downloads until the click**: no `<video>` exists yet, so the page stays fast.
- On click, JavaScript builds the `<video>` (`controls`, `playsinline`, `preload="auto"`, `poster`), inserts it in the frame and plays it **with sound**, because the visitor asked.
- **Only one plays at a time** (a `play` listener pauses the others) and each **pauses when it leaves the screen** (`IntersectionObserver`, threshold 0.2).
- Layout: a wide 16:9 video next to a phone-shaped 9:16 frame on desktop (give the wide one `flex:1 1 0; max-width:820px; min-width:0` with enough selector weight to beat `.vid{flex:none}`), stacked full width on a phone. Each gets a caption: a title and one line.
- The page policy needs `media-src 'self'` (plus `blob:` if the hero uses the Blob loader). The legal pages keep `media-src 'none'`.
- Encode the files as in `ffmpeg-recipes.md`, "Videos the owner sends".
