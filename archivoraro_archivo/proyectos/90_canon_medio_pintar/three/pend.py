# cuántos fotogramas faltan: python3 pend.py TALLER
import json,sys,os
W=sys.argv[1]
print(sum(1 for s in json.load(open(W+'/frV.json')) if not os.path.exists(f"{W}/fV/f_{s['idx']:06d}.h")),'sin huella')
