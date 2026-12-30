# narración del 82 con SU voz (ref «poker», 71), método del 78: bloques de un tirón, 2 tomas por bloque.
import time, json, os, numpy as np, soundfile as sf, torch
from omnivoice.models.omnivoice import OmniVoice, OmniVoiceGenerationConfig
torch.set_num_threads(4)
REF = "Un hombre lleva treinta años perdiendo al póker… a propósito. Esta noche le han tocado cinco cartas perfectas: escalera de color. Y las tira a la mesa sin enseñarlas. Sus tres amigos se reparten el bote, como todos los viernes."
B = [
 "Este soldado se pasó la noche pintándole la cara a una cabeza de cartón, con un francotirador apuntando a su trinchera. Su sargento se la arranca de las manos: ¿Nos están cazando como a conejos… y tú haciendo marionetas? Pero él ni levanta la vista. Solo dice: Quiere una cabeza. Pues le vamos a dar una.",
 "Y se pone más raro. Le pone la gorra de un compañero… le pinta hasta las ojeras… y le mete un cigarro en la boca. Le clava un palo por debajo… y se guarda en el bolsillo una varilla larga y muy recta. Desde ese día, la trinchera entera le llama el titiritero. Oye, titiritero, ¿le ponemos también nombre?",
 "Mientras, al otro lado, el francotirador está teniendo la guerra más fácil del mundo: solo tiene que mirar el borde de la trinchera… y esperar. Así que el titiritero enciende el cigarro y levanta la cabeza despacito, con el humo subiendo. ¡Pam! La cabeza sale volando hacia atrás… y él grita como si le hubieran dado a él.",
 "El francotirador sonríe… y recarga. Pero el titiritero ya tiene la cabeza en las manos: un agujero en la frente… y otro en la nuca. Verás: una bala va recta, como un hilo tenso.",
 "Así que mete la varilla por los dos agujeros, pone el ojo detrás… y la varilla apunta justo al sitio de donde salió. Y al final de la línea, entre las ramas de un árbol roto… brilla una mira. El sargento le pide el fusil… y el francotirador ya no vuelve a recargar."]
json.dump(B, open('bloques.json', 'w'), ensure_ascii=False)
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32)
for k in (0, 1):
    for i, txt in enumerate(B):
        if os.path.exists(f'b{i}_{k}.wav'): continue
        torch.manual_seed(31 + i * 7 + k * 100); t = time.time()
        cfg = OmniVoiceGenerationConfig(num_step=64, class_temperature=.8, guidance_scale=2.0)
        a = np.asarray(m.generate(text=txt, language="es", ref_audio="poker.wav", ref_text=REF, speed=.95, generation_config=cfg)[0], np.float32).squeeze()
        sf.write(f"b{i}_{k}.wav", a, 24000); print(f"b{i}_{k}", round(time.time() - t), 's', round(len(a) / 24000, 2), flush=True)
