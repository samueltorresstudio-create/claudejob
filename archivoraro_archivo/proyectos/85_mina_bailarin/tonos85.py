# frases con diálogo del 85 con su tono (el usuario: «no se diferencia el tono enfadado ni de pregunta»), cada una con la DURACIÓN de su hueco
import json, sys, time, numpy as np, soundfile as sf, torch
from omnivoice.models.omnivoice import OmniVoice, OmniVoiceGenerationConfig
torch.set_num_threads(2); R = json.load(open('refs.json')); S = json.load(open('slots.json'))
J = [('A', '¡¿Tú sabes lo que tienes debajo de las botas?!', ['serio']),
     ('B', '¡Eh, bailarín! ¿Hoy toca bachata… o flamenco?', ['plan']),
     ('C', '¿Esas son sus minas? ¡Si están todas rotas!', ['plan'])]
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32)
for k, txt, refs in J:
    d = S[k][1] - S[k][0] - .16
    for ref in refs:
        for take in (1, 2):
            import os
            if os.path.exists(f'tono_{k}_{ref}_{take}.wav'): continue
            torch.manual_seed(take * 7 + len(ref)); t = time.time()
            cfg = OmniVoiceGenerationConfig(num_step=48, class_temperature=.8)
            a = np.asarray(m.generate(text=txt, language="es", ref_audio=f"{ref}.wav", ref_text=R[ref], duration=d, generation_config=cfg)[0], np.float32).squeeze()
            sf.write(f"tono_{k}_{ref}_{take}.wav", a, 24000); print(k, ref, take, round(time.time() - t), 's', round(len(a) / 24000, 2), flush=True)
