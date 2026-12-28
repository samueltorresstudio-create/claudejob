#!/usr/bin/env python3
# Resume qué cuenta un vídeo público de YouTube (lo ve Gemini, puede fallar en detalles): python3 ver_youtube_gemini.py ID gemini-3.5-flash-lite   (vídeos cortos; máx. 3-4 a la vez, si no da 429)
import json,sys,urllib.request,urllib.error
vid,mod=sys.argv[1],sys.argv[2]
P="Watch and listen to this whole video. In at most 130 words: tell exactly what story or stories the narration tells, in order, with names, places, dates, the trick and the ending. Say its length and whether it is animation, real footage or a person talking. Do not add facts that are not in the video. If you cannot hear or see it, say so."
d={"contents":[{"parts":[{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+vid}},{"text":P}]}],"generationConfig":{"temperature":0}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent",data=json.dumps(d).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"AIzaDummy"})
try:
    j=json.load(urllib.request.urlopen(r,timeout=110)); print("".join(p.get("text","") for p in j["candidates"][0]["content"]["parts"])); print(j.get("usageMetadata"))
except urllib.error.HTTPError as e: print(mod,e.code,e.read().decode()[:500])
except Exception as e: print(mod,repr(e)[:300])
