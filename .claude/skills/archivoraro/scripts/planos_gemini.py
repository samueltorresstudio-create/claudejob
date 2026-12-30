#!/usr/bin/env python3
# Planos, cámara y movimientos de un tramo de un vídeo de YouTube (lo ve Gemini a 5 fps, puede fallar en detalles): python3 planos_gemini.py ID 0 16   (tramos de ~16 s, 4 a la vez)
import json,sys,urllib.request,urllib.error,time
vid,a,b=sys.argv[1:4]; P=f"This is the part from {a}s to {b}s of an animated short. You are an animation director. List every shot in order with start time. For each shot, short and factual: what is on screen and framing; what the camera does (static, push-in, pan, whip, follows, travels to next place without cutting); whether it changes to the next by HARD CUT or by continuous move; how characters move and pose; props and effects; on-screen text. Finally one line on character design (head, face, clothes, limbs), background style, subtitles, and sounds heard. Only what is really there."
t=time.time()
for m in ["gemini-3.5-flash","gemini-3.5-flash-lite","gemini-3.5-flash","gemini-3.5-flash-lite","gemini-flash-latest","gemini-3.5-flash-lite"]:
    if time.time()-t>70: break
    d={"contents":[{"parts":[{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+vid},"video_metadata":{"fps":5,"start_offset":a+"s","end_offset":b+"s"}},{"text":P}]}],"generationConfig":{"temperature":0}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(d).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"AIzaDummy"})
    try:
        j=json.load(urllib.request.urlopen(r,timeout=60)); print("##",a,b,m); print("".join(p.get("text","") for p in j["candidates"][0]["content"]["parts"])); break
    except urllib.error.HTTPError as e: print(m,e.code,file=sys.stderr); time.sleep(3)
    except Exception as e: print(m,repr(e)[:100],file=sys.stderr)
