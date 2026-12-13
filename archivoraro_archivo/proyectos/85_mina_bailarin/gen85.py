# voz del 85 con el método por defecto (voz_local.md): referencia «alegre», bloques largos, speed 1.05, num_step 64, temp .3, 2 tomas
import json, sys, time, numpy as np, soundfile as sf, torch
from omnivoice.models.omnivoice import OmniVoice, OmniVoiceGenerationConfig
torch.set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 8); R = json.load(open('refs.json'))
B = json.load(open('bloques.json')); only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 and sys.argv[1] != 'all' else range(len(B))
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32)
for b in only:
    for take in (1, 2):
        torch.manual_seed(100 * b + take); t = time.time()
        cfg = OmniVoiceGenerationConfig(num_step=64, class_temperature=.3)
        a = np.asarray(m.generate(text=B[b], language="es", ref_audio="alegre.wav", ref_text=R["alegre"], speed=1.05, generation_config=cfg)[0], np.float32).squeeze()
        sf.write(f"b{b}_t{take}.wav", a, 24000); print(b, take, round(time.time() - t), 's', round(len(a) / 24000, 2), flush=True)
