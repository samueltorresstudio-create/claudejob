import json
W=json.load(open('audio/words87.json')); V=json.load(open('audio/words87_voz.json')); src=open('v3/video87.py').read(); ns={}; i=src.index('GUION = ['); exec(src[i:src.index('WF = os')],ns); O=ns['provisional']()
for l in range(16):
    n=[x for x in W if x[3]==l]; o=[x for x in O if x[3]==l]; v=[x for x in V if x[3]==l]; print(l,'viejo %.2f-%.2f (%.2f)  nuevo %.2f-%.2f (%.2f)'%(o[0][0],o[-1][1],o[-1][1]-o[0][0],n[0][0],n[-1][1],n[-1][1]-n[0][0]), 'orig %.2f-%.2f'%(v[0][0],v[-1][1]))
