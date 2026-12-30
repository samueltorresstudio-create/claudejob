#!/usr/bin/env python3
# Gancho literal, primer fotograma, DIBUJO e historia de un vídeo de YouTube (lo ve Gemini):  python3 gancho_y_dibujo.py ID gemini-3.5-flash-lite   (3 a la vez como mucho)
#!/usr/bin/env python3
# Resume qué cuenta un vídeo público de YouTube (lo ve Gemini, puede fallar en detalles): python3 ver_youtube_gemini.py ID gemini-3.5-flash-lite   (vídeos cortos; máx. 3-4 a la vez, si no da 429)
import json,sys,urllib.request,urllib.error
vid,mod=sys.argv[1],sys.argv[2]
P="Watch this video. Reply in exactly 4 lines. HOOK: the first two sentences spoken, word for word. FRAME0: what is seen in the first second. DRAWING: the drawing style (2D stick figure / 2D cartoon / Roblox or 3D / real footage), and how the heads, bodies and backgrounds look. STORY: the whole story with trick and ending, scene by scene, in 130 words, quoting the funniest lines, and its length. Only what is in the video."
d={"contents":[{"parts":[{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+vid}},{"text":P}]}],"generationConfig":{"temperature":0}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent",data=json.dumps(d).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"AIzaDummy"})
try:
    j=json.load(urllib.request.urlopen(r,timeout=110)); print("".join(p.get("text","") for p in j["candidates"][0]["content"]["parts"])); print(j.get("usageMetadata"))
except urllib.error.HTTPError as e: print(mod,e.code,e.read().decode()[:500])
except Exception as e: print(mod,repr(e)[:300])
