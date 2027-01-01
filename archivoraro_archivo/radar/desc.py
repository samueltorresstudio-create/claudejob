#!/usr/bin/env python3
"""python3 desc.py ID… → descripción entera por el RSS de su canal (si está entre los 15 últimos)"""
import sys,re,html,json,radar as r
C=r.lee('canales',{});D=r.lee('datos',{})
for i in sys.argv[1:]:
    c=json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}'))['author_url'].rsplit('/',1)[-1]
    k=(C.get(c) or {}).get('id') or re.search(r'"(?:externalId|channelId)":"(UC[\w-]{22})"',r.g('https://www.youtube.com/'+c)).group(1)
    for e in r.g('https://www.youtube.com/feeds/videos.xml?channel_id='+k).split('<entry>')[1:]:
        if f'<yt:videoId>{i}<' in e: print('\n##',i,c,re.search('<published>(.{10})',e).group(1),re.search(r'views="(\d+)"',e).group(1),html.unescape(re.search('<title>(.*?)</title>',e).group(1)),'\n',html.unescape(re.search('<media:description>(.*?)</media:description>',e,re.S).group(1))[:1500]);break
    else: print('\n##',i,c,'no está en los 15 últimos')
