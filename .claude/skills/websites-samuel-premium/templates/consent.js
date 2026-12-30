/* =============================================================
   Click-to-load embeds and the "Cookie settings" dialog.
   Proven in a real build; the rules behind it are in
   references/security-privacy.md (sections 2 and 3).

   Nothing third-party loads until the visitor presses the button
   on a facade ([data-embed]). If they tick "remember", the choice
   is kept in localStorage for 12 months, never sent anywhere, and
   can be withdrawn from any [data-consent-open] button.

   Per site, change only:
     KEY      the storage key, named after the brand
     ALLOWED  the embed address prefixes this site may load (keep
              them in sync with frame-src in the security policy)
     TEXT     every visible string, in the site's language and voice
   ============================================================= */
(function () {
  "use strict";

  var KEY = "brand-consent";
  var MAX_AGE = 365 * 24 * 3600 * 1000;
  var ALLOWED = [
    "https://www.google.com/maps/embed",
    "https://www.youtube-nocookie.com/embed/"
  ];

  /* Proven Spanish strings. Rewrite them for each site. */
  var TEXT = {
    kicker: "Cookies",
    title: "Tus preferencias",
    lead: "Esta web no usa cookies propias, ni analítica, ni publicidad. Lo único opcional es el mapa de Google.",
    name: "Mapa de Google",
    note: "Si lo activas, Google recibe tu dirección IP y puede guardar cookies suyas. Lo recordamos 12 meses en este navegador.",
    browser: "Las cookies que Google ya haya guardado se borran desde los ajustes de tu navegador. ",
    policy: "Política de cookies",
    policyHref: "cookies.html",
    save: "Guardar",
    cancel: "Cancelar",
    statusOn: function (until) { return "Ahora mismo tienes el mapa de Google activado en este navegador, hasta el " + until + "."; },
    statusOff: "Ahora mismo no tienes nada activado: el mapa de Google no se carga hasta que lo pidas.",
    locale: "es-ES"
  };

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || "null");
      if (!v || v.embeds !== true || !v.at) return null;
      if (Date.now() - Date.parse(v.at) > MAX_AGE) { localStorage.removeItem(KEY); return null; }
      return v;
    } catch (e) { return null; }
  }

  function write(on) {
    try {
      if (on) localStorage.setItem(KEY, JSON.stringify({ embeds: true, at: new Date().toISOString() }));
      else localStorage.removeItem(KEY);
    } catch (e) { /* private window or storage blocked: the choice simply is not remembered */ }
  }

  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === "text") n.textContent = attrs[k];
      else n.setAttribute(k, attrs[k]);
    }
    (kids || []).forEach(function (c) { n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }

  /* ---------------- The facades ---------------- */
  var boxes = Array.prototype.slice.call(document.querySelectorAll("[data-embed]"));
  var shownThisVisit = false;

  function allowed(src) {
    return ALLOWED.some(function (p) { return src.indexOf(p) === 0; });
  }

  function load(box, moveFocus) {
    if (box.querySelector("iframe")) return;
    var src = box.getAttribute("data-embed-src") || "";
    if (!allowed(src)) return;
    var f = el("iframe", {
      src: src,
      title: box.getAttribute("data-embed-title") || "",
      loading: "lazy",
      referrerpolicy: "strict-origin-when-cross-origin",
      sandbox: "allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox",
      allow: "fullscreen",
      allowfullscreen: ""
    });
    box.appendChild(f);
    box.classList.add("is-loaded");
    shownThisVisit = true;
    if (moveFocus) {
      var next = box.querySelector("a[href]");
      if (next) next.focus(); else box.focus();
    }
  }

  function unload(box) {
    var f = box.querySelector("iframe");
    if (f) f.parentNode.removeChild(f);
    box.classList.remove("is-loaded");
    var r = box.querySelector("[data-embed-remember]");
    if (r) r.checked = false;
  }

  boxes.forEach(function (box) {
    var btn = box.querySelector("[data-embed-load]");
    var remember = box.querySelector("[data-embed-remember]");
    if (btn) btn.addEventListener("click", function () {
      if (remember && remember.checked) write(true);
      load(box, true);
      refreshStatus();
    });
  });

  if (read()) boxes.forEach(function (b) { load(b, false); });

  /* ---------------- The settings dialog ---------------- */
  var dlg = null, sw = null, lastFocus = null;

  function isOn() { return !!read() || shownThisVisit; }

  function build() {
    sw = el("input", { type: "checkbox", role: "switch", id: "consent-embeds", "aria-describedby": "consent-embeds-d" });
    var save = el("button", { type: "button", "class": "btn btn-primary btn-sm", text: TEXT.save });
    var cancel = el("button", { type: "button", "class": "btn btn-outline btn-sm", text: TEXT.cancel });

    dlg = el("dialog", { "class": "consent", "aria-labelledby": "consent-t" }, [
      el("p", { "class": "consent-kicker", text: TEXT.kicker }),
      el("h2", { id: "consent-t", "class": "consent-title", text: TEXT.title }),
      el("p", { "class": "consent-lead", text: TEXT.lead }),
      el("div", { "class": "consent-row" }, [
        el("label", { "for": "consent-embeds", "class": "consent-row-text" }, [
          el("b", { text: TEXT.name }),
          el("small", { id: "consent-embeds-d", text: TEXT.note })
        ]),
        el("span", { "class": "consent-switch" }, [sw, el("span", { "class": "consent-knob", "aria-hidden": "true" })])
      ]),
      el("p", { "class": "consent-note" }, [
        TEXT.browser,
        el("a", { href: TEXT.policyHref, text: TEXT.policy }),
        "."
      ]),
      el("div", { "class": "consent-actions" }, [save, cancel])
    ]);

    save.addEventListener("click", function () {
      write(sw.checked);
      if (sw.checked) boxes.forEach(function (b) { load(b, false); });
      else { shownThisVisit = false; boxes.forEach(unload); }
      refreshStatus();
      close();
    });
    cancel.addEventListener("click", close);
    /* The native dialog closes on Escape, but not in every embedded browser */
    dlg.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); close(); } });
    dlg.addEventListener("close", function () { if (lastFocus) lastFocus.focus(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) close(); });
    document.body.appendChild(dlg);
  }

  function open(e) {
    if (e) e.preventDefault();
    if (!dlg) build();
    lastFocus = document.activeElement;
    sw.checked = isOn();
    if (typeof dlg.showModal === "function") dlg.showModal();
    else dlg.setAttribute("open", "");
    sw.focus();
  }

  function close() {
    if (!dlg) return;
    if (typeof dlg.close === "function" && dlg.open) dlg.close();
    else { dlg.removeAttribute("open"); if (lastFocus) lastFocus.focus(); }
  }

  /* The buttons ship with the hidden attribute: no JavaScript, no dead button */
  document.querySelectorAll("[data-consent-open]").forEach(function (b) {
    b.hidden = false;
    b.addEventListener("click", open);
  });

  /* The live status line on the cookie policy page */
  var status = document.querySelector("[data-consent-status]");
  function refreshStatus() {
    if (!status) return;
    var v = read();
    if (v) {
      var until = new Date(Date.parse(v.at) + MAX_AGE)
        .toLocaleDateString(TEXT.locale, { day: "numeric", month: "long", year: "numeric" });
      status.textContent = TEXT.statusOn(until);
    } else {
      status.textContent = TEXT.statusOff;
    }
  }
  refreshStatus();
})();
