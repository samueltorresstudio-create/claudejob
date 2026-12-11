# palabras84.py <mp3> → words84_raw.json (Whisper con tiempo por palabra)
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout, np.float32)
WM = WhisperModel('small', device='cpu', compute_type='int8')
seg,_ = WM.transcribe(a, language='es', word_timestamps=True, beam_size=5, initial_prompt='Francotirador, colleja, el heladero, chimenea, nubecita.')
W = [(round(w.start,3), round(w.end,3), w.word.strip()) for s in seg for w in s.words]
json.dump(W, open(sys.argv[2],'w'), ensure_ascii=False)
for w in W: print(w)
