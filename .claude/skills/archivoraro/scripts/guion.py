import json,sys,urllib.request,time
v=sys.argv[1]
P="Transcribe the narration of this whole video word for word, with the start time of each sentence, and next to each sentence say in max 20 words what is seen and how wide the framing is. At the end, explain the logic of the twist in 3 sentences and say the exact length. Only what is really there."
d={"contents":[{"parts":[{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+v},"video_metadata":{"fps":2}},{"text":P}]}],"generationConfig":{"temperature":0}}
t=time.time()
for m in ["gemini-3.5-flash","gemini-3.5-flash-lite","gemini-flash-latest","gemini-3.5-flash-lite"]:
    if time.time()-t>35: break
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(d).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"AIzaDummy"}),timeout=30)); print("##",m); print("".join(p.get("text","") for p in j["candidates"][0]["content"]["parts"])); break
    except Exception as e: print("--",m,repr(e)[:80]); time.sleep(2)
