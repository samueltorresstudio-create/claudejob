// Preflight for the layer nobody sees: security, privacy, legal pages, copy,
// and the launch checklist (references/launch-checklist.md).
// Zero dependencies (Node 18+). Run it on the site folder before showing
// the user anything and again before every upload:
//
//   node <skill>/templates/preflight.mjs <site folder>
//
// Exit code 1 when anything blocks publishing. Rules and reasons:
// references/security-privacy.md and references/launch-checklist.md.
import { readFileSync, existsSync, readdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const root = process.argv[2] || ".";
const read = (p) => readFileSync(p, "utf8");
const has = (p) => existsSync(join(root, p));
let fails = 0, warns = 0;
const ok = (m) => console.log("  ok    " + m);
const bad = (m) => { fails++; console.log("  FAIL  " + m); };
const warn = (m) => { warns++; console.log("  WARN  " + m); };
const section = (t) => console.log("\n" + t);

const pages = readdirSync(root).filter((f) => f.endsWith(".html"));
if (!pages.includes("index.html")) { console.log("No index.html in " + root); process.exit(1); }
const html = Object.fromEntries(pages.map((f) => [f, read(join(root, f))]));

const metaCsp = (s) => {
  const m = s.match(/<meta[^>]*http-equiv=["']Content-Security-Policy["'][^>]*>/i);
  if (!m) return null;
  const c = m[0].match(/content="([^"]*)"/i) || m[0].match(/content='([^']*)'/i);
  return c ? c[1] : null;
};
const directive = (csp, name) => {
  if (!csp) return null;
  const d = csp.split(";").map((x) => x.trim()).find((x) => x.split(/\s+/)[0] === name);
  return d ? d.split(/\s+/).slice(1) : null;
};
const inlineScripts = (s) => {
  const out = [];
  for (const m of s.matchAll(/<script(\s[^>]*)?>([\s\S]*?)<\/script>/gi)) {
    const attrs = m[1] || "";
    if (/\bsrc\s*=/.test(attrs)) continue;
    const type = (attrs.match(/type\s*=\s*["']([^"']+)["']/i) || [])[1];
    if (type && !/^(text\/javascript|module)$/i.test(type)) continue;
    out.push("'sha256-" + createHash("sha256").update(m[2], "utf8").digest("base64") + "'");
  }
  return out;
};
const visibleText = (s) => s
  .replace(/<!--[\s\S]*?-->/g, " ")
  .replace(/<(script|style)[\s\S]*?<\/\1>/gi, " ")
  .replace(/<[^>]+>/g, " ");

// ------------------------------------------------------------------
section("Files");
for (const f of ["404.html", ".htaccess", "_headers"]) (has(f) ? ok : bad)(f);
const legal = pages.filter((f) => /aviso|legal|impressum|mentions|imprint/i.test(f));
const privacy = pages.filter((f) => /priva/i.test(f));
const cookies = pages.filter((f) => /cookie/i.test(f));
(privacy.length ? ok : bad)("privacy page " + (privacy.join(", ") || "missing"));
(cookies.length ? ok : warn)("cookie page " + (cookies.join(", ") || "missing (fine only if the privacy page covers cookies)"));
(legal.length ? ok : warn)("legal notice / imprint page " + (legal.join(", ") || "missing (required in Spain, Germany, France and others)"));
for (const f of [".env", ".git", ".claude", "review", "node_modules"]) if (has(f)) warn(f + " sits inside the site folder: keep it out of the upload");
for (const f of readdirSync(root)) if (/\.(zip|mov|psd|bak|log)$/i.test(f)) warn(f + " sits inside the site folder: keep it out of the upload");

// ------------------------------------------------------------------
section("Content Security Policy");
const headerFiles = {
  ".htaccess": has(".htaccess") ? (read(join(root, ".htaccess")).match(/Content-Security-Policy\s+"([^"]+)"/) || [])[1] : null,
  "_headers": has("_headers") ? (read(join(root, "_headers")).match(/Content-Security-Policy:\s*(.+)/) || [])[1] : null,
};
for (const [f, csp] of Object.entries(headerFiles)) {
  if (!has(f)) continue;
  if (!csp) { bad(f + " has no Content-Security-Policy"); continue; }
  if (csp.includes("__INLINE_SCRIPT_HASH__")) bad(f + " still carries the __INLINE_SCRIPT_HASH__ placeholder");
  if (!/frame-ancestors/.test(csp)) warn(f + " has no frame-ancestors (it only works as a header)");
}
for (const [f, s] of Object.entries(html)) {
  const csp = metaCsp(s);
  const hashes = inlineScripts(s);
  if (!csp) { warn(f + " has no meta Content-Security-Policy"); }
  else {
    if (/frame-ancestors/.test(csp)) warn(f + ": frame-ancestors in a meta tag is ignored; keep it in the header files");
    const ss = directive(csp, "script-src") || directive(csp, "default-src") || [];
    if (ss.includes("'unsafe-inline'")) bad(f + ": script-src allows 'unsafe-inline'; use the script's hash instead");
    for (const h of hashes) (ss.includes(h) ? ok : bad)(f + ": inline script " + h + (ss.includes(h) ? " allowed by its meta policy" : " is NOT in its meta policy"));
    const st = directive(csp, "style-src") || directive(csp, "default-src") || [];
    if (!st.includes("'unsafe-inline'") && /\sstyle\s*=\s*["']/i.test(s)) bad(f + ": has style=\"\" attributes but its policy blocks inline styles");
    const fa = directive(csp, "form-action");
    /* A form marked data-no-submit never posts: its script builds a WhatsApp
       or mailto link instead, so form-action 'none' is right for it. */
    const posting = [...s.matchAll(/<form\b[^>]*>/gi)].filter((m) => !/data-no-submit/i.test(m[0]));
    if (posting.length && fa && fa.includes("'none'")) bad(f + ": has a <form> that posts but form-action is 'none'; set it to the real endpoint");
    else if (/<form[\s>]/i.test(s) && !posting.length) ok(f + ": form is data-no-submit (never posts), form-action 'none' is right");
    const frameSrc = directive(csp, "frame-src") || [];
    for (const m of s.matchAll(/data-(?:embed|map)-src="([^"]+)"/g)) {
      const origin = new URL(m[1].replace(/&amp;/g, "&")).origin;
      (frameSrc.includes(origin) ? ok : bad)(f + ": embed " + origin + (frameSrc.includes(origin) ? " allowed by frame-src" : " is NOT in frame-src"));
    }
  }
  if (f === "index.html") {
    for (const h of hashes) for (const [hf, hcsp] of Object.entries(headerFiles)) {
      if (hcsp) (hcsp.includes(h) ? ok : bad)(hf + (hcsp.includes(h) ? " carries " : " is MISSING ") + "index.html's inline script hash");
    }
    if (hashes.length) console.log("        index.html inline script hash: " + hashes.join(" "));
  }
}

// ------------------------------------------------------------------
section("Code the policy would block, and risky links");
const failsBefore = fails;
for (const [f, s] of Object.entries(html)) {
  const handlers = [...s.matchAll(/\s(on[a-z]+)\s*=\s*["']/gi)].map((m) => m[1]);
  if (handlers.length) bad(f + ": inline event handlers " + [...new Set(handlers)].join(", "));
  if (/href\s*=\s*["']\s*javascript:/i.test(s)) bad(f + ": javascript: link");
  const blank = [...s.matchAll(/<a\b[^>]*target=["']_blank["'][^>]*>/gi)].filter((m) => !/rel=["'][^"']*noopener/i.test(m[0]));
  if (blank.length) bad(f + ": " + blank.length + " target=\"_blank\" link(s) without rel=\"noopener\"");
}
if (fails === failsBefore) ok("no inline handlers, no javascript: links, every new-tab link has noopener");

// ------------------------------------------------------------------
section("Requests to other companies on page load (must be none)");
let external = 0;
for (const [f, s] of Object.entries(html)) {
  const tags = s.match(/<(script|img|iframe|video|audio|source|embed|object)\b[^>]*>|<link\b[^>]*>/gi) || [];
  for (const t of tags) {
    if (/^<link/i.test(t) && !/rel=["'][^"']*(stylesheet|preload|icon|preconnect|dns-prefetch|modulepreload)/i.test(t)) continue;
    const u = (t.match(/\s(?:src|href)\s*=\s*["'](https?:)?\/\/([^"'/]+)/i) || [])[2];
    if (u) { external++; bad(f + ": loads from " + u + "  " + t.slice(0, 80)); }
  }
  for (const m of s.matchAll(/url\(\s*["']?https?:\/\/([^"')/]+)/gi)) { external++; bad(f + ": CSS loads from " + m[1]); }
}
const assetDir = join(root, "assets");
if (existsSync(assetDir)) for (const f of readdirSync(assetDir).filter((x) => /\.(css|js)$/.test(x))) {
  const s = read(join(assetDir, f));
  for (const m of s.matchAll(/url\(\s*["']?https?:\/\/([^"')/]+)/gi)) { external++; bad("assets/" + f + ": CSS loads from " + m[1]); }
  if (/fonts\.googleapis|fonts\.gstatic|google-analytics|googletagmanager|connect\.facebook/i.test(s)) {
    if (/CONSENT-GATED/.test(s) && !/fonts\.googleapis|fonts\.gstatic/i.test(s)) warn("assets/" + f + ": loads analytics only after consent (CONSENT-GATED). Check in the browser: zero requests to it before Aceptar");
    else { external++; bad("assets/" + f + ": references a tracking or font CDN"); }
  }
}
if (!external) ok("nothing loads from another domain until the visitor asks");


// ------------------------------------------------------------------
section("Launch checklist (references/launch-checklist.md)");
const idx = html["index.html"];
const strip = (x) => x.replace(/<!--[\s\S]*?-->/g, "");
const sub = pages.filter((f) => f !== "index.html" && f !== "404.html");
// SEO files
(has("sitemap.xml") ? ok : bad)("sitemap.xml");
if (has("robots.txt")) (/^sitemap:/im.test(read(join(root, "robots.txt"))) ? ok : warn)("robots.txt" + (/^sitemap:/im.test(read(join(root, "robots.txt"))) ? " points to the sitemap" : " has no Sitemap: line"));
else bad("robots.txt");
if (has("sitemap.xml")) {
  const sm = read(join(root, "sitemap.xml"));
  for (const f of sub.filter((x) => !/gracias|thanks|thank-you/i.test(x))) if (!sm.includes(f)) warn("sitemap.xml does not list " + f);
}
// titles and descriptions, unique
const titles = {}, descs = {};
for (const [f, s] of Object.entries(html)) {
  const t = (s.match(/<title>([^<]*)<\/title>/i) || [])[1];
  const d = (s.match(/<meta\s+name=["']description["']\s+content=["']([^"']*)["']/i) || [])[1];
  if (!t) bad(f + ": no <title>"); else (titles[t] = titles[t] || []).push(f);
  if (!d && f !== "404.html") bad(f + ": no meta description"); else if (d) (descs[d] = descs[d] || []).push(f);
  if (d && (d.length < 70 || d.length > 170)) warn(f + ": meta description is " + d.length + " characters (aim for 70 to 160)");
}
for (const [t, fs] of Object.entries(titles)) if (fs.length > 1) bad("same <title> on " + fs.join(", ") + ": " + t);
for (const [d, fs] of Object.entries(descs)) if (fs.length > 1) bad("same meta description on " + fs.join(", "));
ok(Object.keys(titles).length + " unique titles, " + Object.keys(descs).length + " meta descriptions");
// social card
for (const tag of ["og:title", "og:description", "og:image", "og:url", "twitter:card"]) {
  const re = new RegExp('(property|name)=["\']' + tag + '["\']', "i");
  (re.test(idx) ? ok : bad)("index.html " + tag);
}
const ogImg = (idx.match(/property=["']og:image["']\s+content=["']([^"']+)["']/i) || [])[1];
if (ogImg) {
  const local = ogImg.replace(/^https?:\/\/[^/]+\//, "");
  if (!has(local)) warn("og:image file " + local + " is not in the site folder");
  if (!/og:image:width/.test(idx)) warn("og:image has no width/height (1200x630 is the safe size)");
}
// icons
(has("favicon.ico") || /rel=["'][^"']*icon/i.test(idx) ? ok : bad)("favicon");
(/rel=["']apple-touch-icon["']/i.test(idx) ? ok : warn)("apple-touch-icon" + (/apple-touch-icon/.test(idx) ? "" : " missing (phones use it when the site is saved)"));
// alt text on every image
let noAlt = 0;
for (const [f, s] of Object.entries(html)) for (const m of strip(s).matchAll(/<img\b[^>]*>/gi)) if (!/\salt\s*=/.test(m[0])) { noAlt++; bad(f + ": <img> without alt  " + m[0].slice(0, 70)); }
if (!noAlt) ok("every <img> has an alt (decorative ones alt=\"\")");
// structured data
const ld = [...idx.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi)].map((m) => { try { return JSON.parse(m[1]); } catch (e) { bad("index.html: JSON-LD that does not parse"); return {}; } });
const types = ld.map((x) => x["@type"]).flat();
const localTypes = /LocalBusiness|BeautySalon|HealthAndBeautyBusiness|Restaurant|Store|Dentist|MedicalBusiness|ProfessionalService|HomeAndConstructionBusiness|LegalService|AutoRepair|Hotel|Organization/;
(types.some((t) => localTypes.test(t)) ? ok : warn)("local business schema" + (types.length ? " (" + types.join(", ") + ")" : " missing"));
const biz = ld.find((x) => localTypes.test(x["@type"] || ""));
if (biz) {
  for (const k of ["name", "address", "telephone", "openingHoursSpecification"]) if (!biz[k]) warn("business schema has no " + k);
  if (biz.aggregateRating) warn("business schema carries aggregateRating: Google ignores self-made ratings for local businesses, and a wrong one is a problem");
}
if (/faq/i.test(idx)) (types.includes("FAQPage") ? ok : warn)("FAQPage schema" + (types.includes("FAQPage") ? "" : " missing (the page has FAQs)"));
// pages the checklist expects
const thanks = pages.find((f) => /gracias|thanks|thank-you/i.test(f));
const terms = pages.find((f) => /condicion|terminos|terms/i.test(f));
(thanks ? ok : warn)("thank-you page " + (thanks || "missing (needed when the page has a form)"));
if (thanks && !/name=["']robots["'][^>]*noindex/i.test(html[thanks])) warn(thanks + " should carry <meta name=\"robots\" content=\"noindex\">");
(terms ? ok : warn)("terms page " + (terms || "missing"));
// breadcrumbs on every subpage
for (const f of sub) {
  const s = html[f];
  const crumb = /BreadcrumbList/.test(s) || /aria-label=["'](Estás aquí|Breadcrumb|Migas)/i.test(s);
  if (!crumb) warn(f + ": no breadcrumbs");
}
// conversion furniture on the home page
(/href=["']tel:/i.test(idx) ? ok : warn)("tap-to-call link");
(/wa\.me\/|mailto:|<form/i.test(idx) ? ok : warn)("a way to contact from the page");
(/google\.com\/maps|maps\.apple\.com|openstreetmap/i.test(idx) ? ok : warn)("map or directions link");
(/class=["'][^"']*(mcta|sticky-cta|mobile-cta|cta-bar)/i.test(idx) ? ok : warn)("sticky call to action on phones");
(/FAQPage|class=["'][^"']*faq/i.test(idx) ? ok : warn)("FAQ section");
(/blockquote|class=["'][^"']*(review|quote|testimonial)/i.test(idx) ? ok : warn)("reviews on the page");
(/contest|respond|reply|respuesta|responde/i.test(visibleText(idx)) ? ok : warn)("a response-time promise near the contact options");
// forms: every required field needs a visible error slot
for (const [f, s] of Object.entries(html)) for (const fm of s.matchAll(/<form\b[\s\S]*?<\/form>/gi)) {
  const req = (fm[0].match(/\srequired[\s>]/g) || []).length;
  const errs = (fm[0].match(/field-err|error-msg|aria-invalid|role=["']alert["']/g) || []).length;
  (req && !errs ? warn : ok)(f + ": form " + (req ? req + " required field(s), " + (errs ? "with error messages" : "NO error messages") : "has no required fields"));
}
// analytics only behind consent
const anyGA = Object.values(html).some((s) => /<script[^>]*src=["'][^"']*googletagmanager|<script[^>]*>[^<]*gtag\(/i.test(strip(s)));
if (anyGA) bad("Google Analytics is in the HTML itself: load it from the consent script, only after Aceptar");

// ------------------------------------------------------------------
section("Technical base and publishing (launch checklist items 31 to 40)");
// language, viewport, canonical, one h1
for (const [f, s] of Object.entries(html)) {
  const t = strip(s);
  (/<html[^>]*\slang=["'][a-z]{2}/i.test(t) ? ok : bad)(f + ": <html lang>");
  (/<meta[^>]*name=["']viewport["']/i.test(t) ? ok : bad)(f + ": viewport meta");
  if (f !== "404.html" && !/noindex/i.test(t)) (/<link[^>]*rel=["']canonical["']/i.test(t) ? ok : warn)(f + ": canonical link" + (/rel=["']canonical["']/i.test(t) ? "" : " missing"));
  const h1 = (t.match(/<h1[\s>]/gi) || []).length;
  if (f !== "404.html") (h1 === 0 || h1 > 2 ? warn : ok)(f + ": " + h1 + " h1" + (h1 === 0 ? " (needs one)" : h1 > 2 ? " (only one should ever be visible)" : ""));
}
// images: width and height stop the page jumping
let noSize = 0;
for (const [f, s] of Object.entries(html)) for (const m of strip(s).matchAll(/<img\b[^>]*>/gi)) if (!/\swidth\s*=/.test(m[0]) || !/\sheight\s*=/.test(m[0])) { if (/\sdata-src=/.test(m[0]) && !/\ssrc=/.test(m[0])) continue; noSize++; }
(noSize ? warn : ok)(noSize ? noSize + " <img> without width and height (the page will jump while loading)" : "every <img> has width and height");
// broken internal links and anchors
let brokenLinks = 0;
const idsOf = (s) => new Set([...strip(s).matchAll(/\sid=["']([^"']+)["']/g)].map((m) => m[1]));
const allIds = Object.fromEntries(Object.entries(html).map(([f, s]) => [f, idsOf(s)]));
for (const [f, s] of Object.entries(html)) for (const m of strip(s).matchAll(/\shref=["']([^"']+)["']/g)) {
  let h = m[1].replace(/&amp;/g, "&");
  if (/^(https?:|mailto:|tel:|javascript:|data:|\/\/)/i.test(h) || h === "#") continue;
  const [pathPart, hash] = h.split("#");
  const file = pathPart.split("?")[0];
  const target = file || f;
  if (file && !has(file.replace(/^\//, ""))) { brokenLinks++; bad(f + ": link to a file that is not there: " + h); continue; }
  if (hash && html[target] && !allIds[target].has(hash)) { brokenLinks++; bad(f + ": link to #" + hash + " but " + target + " has no such id"); }
}
for (const [f, s] of Object.entries(html)) for (const m of strip(s).matchAll(/\s(?:src|poster)=["']([^"':]+?)["']/g)) {
  const file = m[1].split("?")[0].replace(/^\//, "");
  if (file && !/^(#|data)/.test(file) && !has(file)) { brokenLinks++; bad(f + ": missing file " + m[1]); }
}
if (!brokenLinks) ok("no broken internal links, anchors or files");
// the 404 page and how the host serves it
if (html["404.html"]) {
  (/noindex/i.test(html["404.html"]) ? ok : warn)("404.html is noindex" + (/noindex/i.test(html["404.html"]) ? "" : " (add <meta name=\"robots\" content=\"noindex\">)"));
  (/href=["'](index\.html|\/)["'#]/.test(html["404.html"]) ? ok : warn)("404.html links back to the home page");
}
if (has(".htaccess")) (/ErrorDocument\s+404/i.test(read(join(root, ".htaccess"))) ? ok : warn)(".htaccess serves 404.html with status 404 (ErrorDocument)");
// Spanish ID check letters (DNI and NIE) in the visible text of every page
const dniLetters = "TRWAGMYFPDXBNJZSQVHLCKE";
let badId = 0;
for (const [f, s] of Object.entries(html)) {
  const t = visibleText(s);
  for (const m of t.matchAll(/\b(\d{8})[\s-]?([A-Z])\b/g)) if (dniLetters[Number(m[1]) % 23] !== m[2]) { badId++; bad(f + ": DNI " + m[1] + m[2] + " has the wrong check letter (should be " + dniLetters[Number(m[1]) % 23] + ")"); }
  for (const m of t.matchAll(/\b([XYZ])[\s-]?(\d{7})[\s-]?([A-Z])\b/g)) {
    const n = Number(({ X: "0", Y: "1", Z: "2" })[m[1]] + m[2]);
    if (dniLetters[n % 23] !== m[3]) { badId++; bad(f + ": NIE " + m[1] + m[2] + m[3] + " has the wrong check letter (should be " + dniLetters[n % 23] + ")"); }
  }
}
if (!badId) ok("any DNI or NIE in the text has a valid check letter");
// Spain Spanish: words that read as Latin American or translated
if (/lang=["']es/i.test(idx || "")) {
  const latam = /\b(agendar|agéndalo|agenda tu cita|celular|computadora|ahorita|acá|platicar|chévere|checar|carro|plata|ustedes|lindo|linda)\b/gi;
  let lat = 0;
  for (const [f, s] of Object.entries(html)) {
    const t = visibleText(s).replace(/<blockquote[\s\S]*?<\/blockquote>/g, "");
    const hit = [...new Set((t.match(latam) || []).map((w) => w.toLowerCase()))];
    if (hit.length) { lat++; warn(f + ": check these words for Spain Spanish (references/copy-spain-spanish.md): " + hit.join(", ")); }
  }
  if (!lat) ok("no Latin American words flagged");
}

// ------------------------------------------------------------------
section("Owner data still missing (every one blocks publishing)");
let fills = 0;
for (const [f, s] of Object.entries(html)) {
  const list = [...s.replace(/<!--[\s\S]*?-->/g, "").matchAll(/class="fill"[^>]*>([^<]*)</g)].map((m) => m[1].trim());
  if (list.length) { fills += list.length; bad(f + ": " + [...new Set(list)].join(" | ")); }
}
if (!fills) ok("no placeholders left");

// ------------------------------------------------------------------
section("Copy gate (every page)");
const stock = /\b(leverage|seamless|empower|unlock|robust|actionable|data-driven|solutions|testament|landscape|delve|elevate)\b/gi;
let copyHits = 0;
for (const [f, s] of Object.entries(html)) {
  const text = visibleText(s);
  const dashes = (text.match(/\u2014/g) || []).length;
  const words = [...new Set((text.match(stock) || []).map((w) => w.toLowerCase()))];
  if (dashes) { copyHits++; bad(f + ": " + dashes + " em dash(es)"); }
  if (words.length) { copyHits++; bad(f + ": stock words " + words.join(", ")); }
}
if (!copyHits) ok("zero em dashes, zero stock words");

// ------------------------------------------------------------------
console.log("\n" + (fails ? fails + " to fix" : "Nothing blocks publishing") + (warns ? ", " + warns + " warning(s) to read" : "") + ".");
process.exit(fails ? 1 : 0);
