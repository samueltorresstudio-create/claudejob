#!/usr/bin/env python3
"""buscar_repes.py "búsqueda 1" "búsqueda 2" … → títulos y visitas de lo que ya hay en YouTube (vídeos y Shorts) para saber si una idea está hecha.
Usar 6–10 búsquedas por idea, en español, inglés y portugués, contando la historia con palabras distintas. Encontrar algo es seguro; NO encontrar nada no es garantía."""
import json, re, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36", "Accept-Language": "en-US,en;q=0.9" if "--originales" in sys.argv else "es-ES,es;q=0.9", "Cookie": "SOCS=CAI"}
VISTAS = "--vistas" in sys.argv      # ordena por visitas
HL = "en" if "--originales" in sys.argv else "es"      # con hl=es YouTube traduce los títulos ingleses y parecen españoles: para saber si algo ESTÁ en español, --originales
def txt(o): return (o or {}).get("simpleText") or "".join(r.get("text", "") for r in (o or {}).get("runs", [])) or (o or {}).get("content", "")
def anda(o, R):
    if isinstance(o, dict):
        v = o.get("videoRenderer"); s = o.get("shortsLockupViewModel")
        if v: R.append((txt(v.get("title")), txt(v.get("shortViewCountText")), txt(v.get("lengthText")), v.get("videoId")))
        if s: m = s.get("overlayMetadata", {}); a = o["shortsLockupViewModel"].get("accessibilityText", ""); vv = re.search(r",\s*([\d.,]+\s*(?:mil|M|K|millones|millón|thousand|million)?(?:\s*de)?)\s*(?:visualizaciones|vistas|views)", a); R.append((txt(m.get("primaryText")) or a, txt(m.get("secondaryText")) or (vv.group(1) if vv else a[-60:]), "Short", s.get("entityId", "").replace("shorts-shelf-item-", "")))
        for x in o.values(): anda(x, R)
    elif isinstance(o, list):
        for x in o: anda(x, R)
def busca(q):
    try: h = urllib.request.urlopen(urllib.request.Request("https://www.youtube.com/results?hl=" + HL + "&search_query=" + urllib.parse.quote(q) + ("&sp=CAMSAhAJ" if VISTAS else ""), headers=UA), timeout=30).read().decode("utf8", "ignore")
    except Exception as e: return q, f"ERROR {e}"
    m = re.search(r"ytInitialData\s*=\s*(?=\{)", h)
    if not m: return q, f"sin datos ({len(h)} letras)"
    R = []; anda(json.JSONDecoder().raw_decode(h, m.end())[0], R); return q, R
sys.argv = [a for a in sys.argv if a not in ("--vistas", "--originales")]
vistos = set()
with ThreadPoolExecutor(3) as ex:
    for q, R in ex.map(busca, sys.argv[1:]):
        print("\n##", q, "·", R if isinstance(R, str) else f"{len(R)} resultados")
        for t, v, d, i in (R if isinstance(R, list) else [])[:22]:
            if i not in vistos: vistos.add(i); print(f"  {d or '':>6} {v or '':<22} {t[:110]}  [{i}]")
