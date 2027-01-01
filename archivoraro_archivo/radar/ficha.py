#!/usr/bin/env python3
"""python3 ficha.py @canal… → los 15 últimos de cada canal por su RSS: fecha, visitas, título y descripción (la página del vídeo pide «no soy un robot»)."""
import sys,re,html,radar as r
from concurrent.futures import ThreadPoolExecutor as T
def f(c):
    try:
        h=r.g(f'https://www.youtube.com/{c}',14);i=re.search(r'"(?:externalId|channelId)":"(UC[\w-]{22})"',h).group(1);return c,i,r.g('https://www.youtube.com/feeds/videos.xml?channel_id='+i)
    except Exception as e: return c,None,repr(e)[:80]
with T(5) as ex: R=list(ex.map(f,sys.argv[1:]))
for c,i,x in R:
    print('\n##',c,i or x)
    for e in x.split('<entry>')[1:]:
        g=lambda p:(re.findall(p,e,re.S) or [''])[0]
        print(f"{g('<published>(.{10})')} {int(g(r'views=\"(\d+)\"') or 0)/1e6:6.2f}M {g('<yt:videoId>(.*?)<')} {html.unescape(g('<title>(.*?)</title>'))[:80]} | {html.unescape(g('<media:description>(.*?)</media:description>'))[:330]!r}")
