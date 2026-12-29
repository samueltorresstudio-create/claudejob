# Security and Privacy: the Layer Nobody Sees

A site that looks like it cost thousands must also behave like it. Nobody admires a security header, but every public site is probed by bots within hours of going live, a real business carries legal duties the moment its site collects anything, and visitors trust a page more when it tells them plainly what happens to their data. On a static site the attack surface is small, so doing this right is cheap. Three things matter: **what the page is allowed to load and run**, **what it tells other companies about the visitor**, and **the legal pages**. All three are built in the first pass (Phase 8), audited in Phase 9, and gated in Phase 10. None of it is left for "later".

Everything here happened in a real build (a laser and beauty centre in Spain). The ready-to-copy files live in `templates/` beside this folder.

**This is not legal advice, and say so once to the user when the legal pages come up.** You write solid, standard pages from the business's real facts; the owner is responsible for them, and a business that handles health data or runs large-scale marketing should have them reviewed by a professional.

## 1. The principle: nothing leaves the page until the visitor asks

On first load, a finished site makes **zero requests to any other company**. Prove it in the page (it must return an empty list):

```js
performance.getEntriesByType('resource').map(r => r.name).filter(u => !u.startsWith(location.origin))
```

What that rule means in practice:

- **Fonts are self-hosted.** Download the `.woff2` files once at build time into `assets/fonts/`, split into a `latin` and a `latin-ext` subset with `unicode-range` so the extended one only downloads when a character needs it, and `preload` the one or two files the first screen uses. Never link Google Fonts' servers: every visit then sends the visitor's IP to Google without consent, and in 2022 a German court (LG München I) ordered a site owner to pay a visitor damages for exactly that.
- **No analytics by default.** Most small businesses never look at them. If the user wants numbers, use a cookieless tool that stores no personal data, name it in the privacy policy, and add it to the security policy. Anything that sets cookies or fires a tracking pixel (Google Analytics, Meta Pixel, TikTok) needs the consent banner in section 4, and nothing of it may load before the visitor says yes.
- **Every third-party embed sits behind a click-to-load facade** (section 2): maps, YouTube and Vimeo, booking widgets, Instagram feeds, chat bubbles. A drawn placeholder shows first, and the real embed only loads when the visitor presses the button.
- **Contact buttons are fine as links.** WhatsApp, `tel:` and `mailto:` are navigations the visitor starts, so they need no consent, but the privacy policy says what happens to a message, and the footer carries one short line about it (section 5).
- **Outbound links** carry `rel="noopener noreferrer"`, and the Referrer-Policy header (section 6) makes sure other sites learn at most the domain, never the page.
- **No spam CAPTCHA from Google.** reCAPTCHA loads Google on every page with a form. A hidden honeypot field (a text input real visitors never see or fill; drop the submission when it has a value) stops most bots at zero privacy cost.

## 2. The click-to-load facade (maps and other embeds)

The proven shape, from the map in a "How to find us" section:

```html
<div class="where-map" data-embed tabindex="-1"
     data-embed-src="https://www.google.com/maps/embed?origin=mfe&amp;pb=!1m3!2m1!1sBrand,+Street+1,+City!6i17"
     data-embed-title="Map showing Brand at Street 1, City">
  <div class="map-gate">
    <svg class="map-art" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
      <!-- streets, a plaza and a pin, drawn by hand in the brand's palette -->
    </svg>
    <div class="map-card">
      <p class="map-card-title">Street 1, City</p>
      <p class="map-card-note">The map is Google's. Loading it sends Google your IP address, and Google may set its own cookies. <a href="cookies.html">More</a></p>
      <div class="map-card-actions">
        <button type="button" class="btn btn-primary btn-sm" data-embed-load>Show the map</button>
        <label class="map-remember"><input type="checkbox" data-embed-remember> Remember on this browser</label>
      </div>
    </div>
  </div>
  <a class="where-open" href="https://www.google.com/maps/dir/?api=1&amp;destination=..." target="_blank" rel="noopener noreferrer">Open in Google Maps</a>
</div>
```

Rules that each cost a round of fixes to learn:

- **The placeholder is designed, not a grey box.** Draw the neighbourhood abstractly in SVG (a few streets, a plaza, one main street, a pin with a slow pulse ring that stops under reduced motion). It is decorative, so `aria-hidden`. Put the card on one side and the pin on the other so the card never hides the pin.
- **The card lives in the normal flow, never absolutely positioned over the box.** Make the box `display:flex; flex-direction:column`, the gate `flex:1` with a `min-height` and bottom padding that reserves room for the "Open in Google Maps" button, and the drawing `position:absolute; inset:0` behind it. At 375px the card's text wraps to more lines, and an absolute card overlapped the button in a real build. In flow, the box simply grows.
- **Use Google's final embed address.** The old `maps.google.com/maps?q=...&output=embed` form answers with a 301 redirect to `https://www.google.com/maps/embed?origin=mfe&pb=!1m3!2m1!1s<query>!6i<zoom>`. Link the final one: one hop less, and the security policy only has to allow `https://www.google.com`. Opening that address directly in a tab shows "must be used in an iframe", which is normal.
- **The iframe the script creates** carries `sandbox="allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox"` (the map works; it can never navigate your page), `referrerpolicy="strict-origin-when-cross-origin"`, `loading="lazy"` and a real `title`.
- **Only whitelisted addresses load.** The script refuses any `data-embed-src` that does not start with an allowed prefix, and the security policy's `frame-src` enforces the same thing a second time.
- **YouTube** uses `https://www.youtube-nocookie.com/embed/ID`, behind the same kind of facade (the video's poster frame, a play button, the same honest note).
- **Without JavaScript**, hide the button (`html:not(.js) .map-card-actions{display:none}`); the "Open in Google Maps" link still works.

The script is `templates/consent.js`. It loads the embed on click, remembers the choice only when the visitor ticks the box (in `localStorage`, with a date, expiring after 12 months, wrapped in try/catch for private windows), and builds the preferences dialog in section 3. It builds every element with `createElement` and `textContent`, never `innerHTML`.

## 3. The preferences dialog ("Configurar cookies")

Consent must be as easy to withdraw as it was to give, so every page carries a "Cookie settings" button in the footer and the cookie policy repeats it next to a live status line. It opens one small dialog with an on/off switch per optional service, a Save button and a Cancel button of equal weight, and one honest sentence: cookies a third party already stored are deleted from the browser's own settings, not from the site.

Build it on the native `<dialog>` with `showModal()`: focus trapping, an inert background and Escape come free. Two gotchas from the real build:

- **A global reset of `*{margin:0}` pushes the dialog into the top-left corner**, because the browser centres it with `margin:auto`. Put `margin:auto` back on the dialog's own class.
- **Escape did not close it in the embedded preview browser** (the key reached the page, but the native close never fired). Add a `keydown` listener for Escape that calls your own close function. It costs one line and works everywhere.

The switch is a real `<input type="checkbox" role="switch">` with a label, styled over a knob. The footer buttons start with the `hidden` attribute and the script reveals them, so a visitor without JavaScript never sees a button that does nothing.

## 4. Banner or no banner

European rules (the ePrivacy Directive, applied through each country's law, in Spain the LSSI and the AEPD cookie guide) require consent before storing or reading anything on the visitor's device, **except** what is strictly necessary or what the visitor explicitly asked for. Remembering that someone asked to see the map falls in the second group.

- **When nothing optional runs before a click** (self-hosted fonts, no analytics, facades on every embed), **no banner is needed**. Say it in the cookie policy in one sentence ("that's why no notice pops up when you arrive: there is nothing to accept"), and tell the user plainly, because they will expect to see one. It is the stronger position, and it keeps the cinematic first screen clean.
- **When something that needs consent is added** (analytics with cookies, marketing pixels, an embed that must load immediately), a banner becomes mandatory, and it must: offer Accept and Reject with the same size and weight on its first layer; have no pre-ticked boxes; load nothing optional before the answer; stay reachable afterwards through the "Cookie settings" button; and ask again after 12 months at most. Build it as a small card at the bottom of the screen, never a wall over the hero.

## 5. The legal pages

### Which pages, by where the business operates

Ask where the business is established before writing a word. The common cases:

| Where | What the site needs |
|---|---|
| Spain | **Aviso legal** (identity of the owner, LSSI art. 10), **Política de privacidad** (GDPR art. 13 and the LOPDGDD), **Política de cookies** (LSSI art. 22.2) |
| Rest of the EU and EEA | A privacy policy (GDPR art. 13) and cookie information, plus the national identity page where one exists: Germany's **Impressum** (§ 5 DDG), France's **mentions légales** (LCEN art. 6), and Italy expects the VAT number (partita IVA) on the site |
| United Kingdom | A privacy notice (UK GDPR) and cookie information (PECR); a limited company also shows its registered name, number and office |
| United States | A privacy policy. California's CalOPPA requires one of any site that collects personal information from California residents, and several states add more for larger businesses |
| Anywhere else | A privacy notice as good practice, and ask the user whether their country has its own rule |

Do not add the old EU online dispute resolution (ODR) link that many templates still carry: that platform closed in July 2025.

### Never invent the owner's identity

Name or company name, tax ID, contact email, company register details: none of it may be guessed, taken from the user's own account, or filled with a plausible fake. Write each one as a visible placeholder:

```html
<span class="fill">[Nombre y apellidos, o razón social]</span>
```

style `.fill` so nobody can miss it (an amber background and a dashed outline), add a comment at the top of each legal page (`<!-- BEFORE PUBLISHING: fill every class="fill" -->`), and ask the user for the data once they have seen the site (Phase 9), as a clickable question: "I have them now" or "Leave them marked for later". **GATE in Phase 10: `class="fill"` must return zero hits before any upload.**

### Write them like the rest of the site

- **Plain words, in the site's own form of address** (the same tú or usted, you or formal), short numbered sections, and the short version first: a three or four sentence summary at the top of the privacy policy ("the short version first: this site has no forms, no analytics and no cookies of its own...") before the detail.
- **Only claim what is true.** Do not write "we send promotions" unless they do; phrase it as a condition ("if we ever send offers, it will only be after you said yes"). Retention periods and who receives data are commitments the owner has to keep, so tell the user which lines to check with the business.
- **Date every page** ("Updated on ..."), and change the date when a page changes.
- **Verify every outside link before citing it**, with a real request (`curl.exe -s -o NUL -L -w "%{http_code}" <url>`). In the real build one data-protection agency subdomain never answered and was left out.
- **Watch for copy that goes stale when a visual changes.** When the shop-window posters in the hero were replaced, an FAQ answer still said the prices were "in our window". Search the whole site for sentences that describe what just changed.

### What goes in each page (the Spanish build as the worked example)

**Aviso legal:** 01 Who runs the site (a card: owner, tax ID, trading name, address, phone, email, activity, and the company register entry if it is a company); 02 Using the site (good faith, no attempts on the server, no malware); 03 Prices and information (the confirmed price is the one agreed before the service; general information never replaces the in-person assessment, which matters for health and beauty services); 04 Photos, texts and design; 05 Links to other sites; 06 Liability; 07 Applicable law (and, for consumers, the courts of their own home).

**Privacy policy:** the short version; 01 Controller (the same identity card); 02 What data, split by moment (just visiting: nothing collected by the business, and the hosting server's technical logs; loading an embed; writing or calling; visiting the premises); 03 A table with three columns, *what for*, *legal basis* (GDPR art. 6.1 a, b, c or f, and art. 9.2.a for special categories) and *how long*; 04 Who receives it (authorities when the law requires it, processors under contract per art. 28, and WhatsApp or the form service when the visitor chooses them); 05 Transfers outside the EU (the EU and US Data Privacy Framework or standard contractual clauses for Meta and Google); 06 Rights in plain words (see, correct, delete, object or restrict, take away, withdraw consent), how to use them, the one-month answer time, and the right to complain to the national authority (in Spain the AEPD, www.aepd.es); 07 Minors (14 in Spain; the GDPR default is 16 where a country has not lowered it); 08 How the data is protected; 09 Changes.

**Special categories need a sentence of their own.** A clinic, a beauty centre that uses lasers, a physiotherapist or a gym that asks about injuries all handle health data (GDPR art. 9). The privacy policy says so, and says that it is only collected with written consent at the premises.

**Cookie policy:** the short version plus a live status box ("Right now you have nothing switched on") with the "Cookie settings" button; 01 What cookies are (including local storage, which the law treats the same); 02 A table with one row per item: *name*, *whose*, *what for*, *how long*, *needs your permission?* (the site's own consent note: no, the visitor asked for it; Google's cookies when the map loads: yes, only after the click); 03 Links to other sites; 04 Changing your mind (the dialog, plus the browser's own settings for cookies a third party already stored); 05 Changes.

### How the legal pages are built

- **Separate small pages beside `index.html`** (`aviso-legal.html`, `privacidad.html`, `cookies.html`), sharing `assets/legal.css` (template in `templates/`), with the brand's tokens and the self-hosted fonts, latin subset only. They load `consent.js` and nothing else: no cursor, no scroll effects. People come here to read.
- **Layout:** a sticky side menu with the three pages and an "on this page" index on desktop; the three pages as pill buttons on the phone; the owner's details in a card; tables inside a wrapper with `overflow-x:auto`.
- **The grid column must be `minmax(0,1fr)` and the article `min-width:0`.** Otherwise the widest table stretches the whole page, and in the real build the privacy page scrolled sideways at 375px (542px of page on a 375px screen).
- **The home page footer** gets a small legal row (legal notice, privacy, cookies and the "Cookie settings" button, each at least 44px tall with no default button padding, which knocks it out of line) and one first-layer line for the contact channel: "If you message us on WhatsApp or call, we only use your details to answer and book you in. How we look after them."
- **A branded `404.html`** in the same style, `noindex`, with root-relative paths (`/assets/...`), because the host serves it at any depth.

### Forms change the picture

When the site has a form (Phase 8 of the skill), add:

- a first-layer note right under the submit button: who receives the message, what for, and a link to the privacy policy;
- no pre-ticked boxes, and a separate, unticked box only if the business wants to send marketing;
- the form service named in the privacy policy as a processor, with where it stores data;
- the honeypot from section 1 instead of a CAPTCHA;
- **`form-action` in the security policy set to the real endpoint** (`form-action 'self' https://formspree.io`), plus `connect-src` if the form posts with `fetch`. The default policy in section 6 blocks every form submission on purpose, because a site without a form should not be able to post anywhere.

## 6. Security: what the page is allowed to do

### The Content Security Policy

It lists the only places the page may load things from and run code from. Written for this skill's architecture:

```
default-src 'self';
script-src 'self' 'sha256-<hash of the one inline script>';
style-src 'self' 'unsafe-inline';
img-src 'self' data:;
font-src 'self';
media-src 'self' blob:;
connect-src 'self';
frame-src https://www.google.com;
object-src 'none';
base-uri 'self';
form-action 'none';
frame-ancestors 'none';
upgrade-insecure-requests
```

Why each part is there:

- **`script-src` with a hash, never `'unsafe-inline'`.** The only inline script is the small safety net in the page head that removes the `js` class if `main.js` never starts. Its SHA-256 hash lets exactly those bytes run and nothing else. The hash covers everything between `<script>` and `</script>`, spaces and line breaks included, so **any edit to that script means recalculating the hash in all three places** (the page's meta tag, `.htaccess` and `_headers`). `templates/preflight.mjs` computes it and checks all three.
- **No `onclick=` attributes and no `javascript:` links anywhere.** The policy blocks them, and they are bad practice anyway.
- **`style-src 'unsafe-inline'`** is the one accepted trade-off: the page's CSS lives in `<style>` blocks and some elements carry `style="--i:3"` custom properties. Style injection is a minor risk once scripts are locked down.
- **`media-src blob:` and `connect-src 'self'`** are what the Blob video loader in `scrub-pipeline.md` needs: it `fetch`es the video from the site and plays it from a `blob:` URL.
- **`img-src data:`** covers the inline SVG noise used for grain in CSS.
- **`frame-src`** lists only what the facades may load. With no embeds at all it is `'none'`.
- **Where each line can live.** Put the policy in a `<meta http-equiv="Content-Security-Policy">` tag at the very top of `<head>`, so it protects the page on any host, and repeat it as an HTTP header through the host's file (below). **`frame-ancestors` and `upgrade-insecure-requests` go in the header only**: browsers ignore `frame-ancestors` in a meta tag and log a warning.
- **The legal pages use a stricter meta policy of their own** (`style-src 'self'`, `frame-src 'none'`, `media-src 'none'`: no inline styles at all). The browser applies the header and the meta tag together, so the stricter one wins on those pages. If a legal or 404 page has even one `style=""` attribute, move it into the stylesheet.

### The other headers

| Header | Value | What it stops |
|---|---|---|
| Strict-Transport-Security | `max-age=31536000; includeSubDomains` | The browser refuses plain http to this domain for a year. Leave out `preload` unless the owner commits to HTTPS on every subdomain forever |
| X-Content-Type-Options | `nosniff` | The browser guessing file types, which can turn an upload into a script |
| X-Frame-Options | `DENY` | Other sites putting this one inside a frame to trick clicks (the older twin of `frame-ancestors`) |
| Referrer-Policy | `strict-origin-when-cross-origin` | Other sites learning which page the visitor came from |
| Permissions-Policy | `camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()` | Any script or embed asking for the camera, microphone, location or interest tracking |
| Cross-Origin-Opener-Policy | `same-origin` | A window opened from the site reaching back into it |
| Cross-Origin-Resource-Policy | `same-origin` | Other sites' pages hotlinking the hero video and images, and paying nothing for the bandwidth |

### The host's file

- **Hostinger (Apache or LiteSpeed): `.htaccess`** (`templates/.htaccess`). It forces HTTPS with a guard against redirect loops behind a proxy (`RewriteCond %{HTTP:X-Forwarded-Proto} !https`); turns off folder listings (`Options -Indexes`); refuses dotfiles except `.well-known`, plus `.zip`, `.bak`, `.log`, `.env`, `.py`, `.md` and friends in case one is uploaded by mistake; denies `_headers`; sends the headers above; points `ErrorDocument 404` at `/404.html`; and sets caching (HTML never cached, versioned CSS, JS and video for a month, fonts for a year).
- **Netlify and Cloudflare Pages: `_headers`** (`templates/_headers`), the same headers in their format, and both hosts read it from a drag-and-drop upload too.
- **GitHub Pages reads neither.** There only the meta policy applies, so clickjacking protection and HSTS depend on GitHub. Tell the user that plainly if they pick it.
- Ship both files: each host ignores the other's.

### Versioned URLs (the other half of caching)

Long caching only works when a changed file gets a new address. Every asset that can change carries `?v=N` in every place it is referenced: the `<script>` tags, CSS `url()`s, and the JavaScript constants that name the videos and the poster. **When a file is replaced under the same name** (a re-encoded hero, a new poster), bump its version everywhere, and update the byte counts the loading ring uses. In the real build, a re-encoded hero would otherwise have kept showing the old posters to returning visitors for a month.

### What never ships

Raw footage, review folders, the project's `.claude/` folder, zips, `.env` files and keys stay outside the upload. Zip only the pages, `assets/` and the host files (the command is in `deploy.md`).

## 7. Verify it (Phase 9), in numbers

Run `node templates/preflight.mjs <site folder>` first: it checks the script hash in all three places, looks for inline handlers and `javascript:` links, lists every outside address the pages load (links excluded), finds `target="_blank"` without `noopener`, counts `class="fill"` placeholders, runs the em dash and stock-word copy gate across every page, and confirms the legal pages, the 404 page and both host files exist. Then in the browser:

1. **Zero outside requests on load**, with the one-liner from section 1, on every page.
2. **Zero policy violations.** Before clicking through the whole site, add `document.addEventListener('securitypolicyviolation', e => console.warn(e.violatedDirective, e.blockedURI))`, then read the console.
3. **The facade cycle:** a click creates the frame and one request goes to the allowed address, and the frame's `load` event fires. Switching it off in the dialog removes the frame, brings the placeholder back and deletes the stored choice. Switching it on with the box ticked, then reloading, loads it by itself. The stored value carries a date.
4. **The dialog:** centred, focus inside it on open, Escape closes it, focus returns to the button that opened it.
5. **At 375px:** the facade card does not touch the "Open in Google Maps" button; the legal pages have no sideways scroll (`document.documentElement.scrollWidth === innerWidth`); every legal link and button is 44px tall.
6. **Report the placeholders to the user** as a short list of what you need from them.

**A preview-pane trap:** the app's built-in browser may paint a third-party frame as an empty box in its screenshots even when the map has loaded correctly. Do not chase it. The `load` event, the resource entry and the absence of violations are the proof; ask the user to confirm the map in their own browser, and say that you could not see it painted.

## 8. Verify it live (Phase 10)

After the upload, with real requests:

- `curl.exe -sI https://<site>/` shows every header from section 6, the policy included.
- `curl.exe -sI http://<site>/` answers with a 301 to the https address (the host may do this itself).
- `https://<site>/.htaccess` and `https://<site>/_headers` answer 403 or 404, never the file.
- A made-up path shows the branded 404 page.
- The browser console on the live site is clean, with no policy violations.
- Optional, as a **security receipt** next to the speed receipts: run the live address through Mozilla's HTTP Observatory (developer.mozilla.org/en-US/observatory) and show the user the grade. A static site built this way should score at the top.

## 9. Saying it to the user

In plain words, about as short as this:

- "Your site doesn't tell Google or anyone else anything about a visitor until they ask for it. That's why there's no cookie notice: there's nothing to accept."
- "The map only loads if someone presses 'Show the map'. Before that, they see a map I drew."
- "I've added the legal notice, privacy policy and cookie policy. To publish them I need three things from you: the owner's name or company name, the tax ID and a contact email."
- "The site also gives the browser security rules: it only runs its own code, nobody can embed it inside another page, and it always travels encrypted."
