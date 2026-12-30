import json,base64,cv2,os,sys
H=json.load(open('heads.json'));C=json.load(open('calco.json'))
NM={"6":"decidido","25":"contento","40":"chulo","41":"ahogo","44":"susto O","45":"silbar","47":"chulo cejas en V","56":"paz","83":"presión","39":"deadpan","110":"chulo 2",
 "360":"rabia dientes (grito)","338":"rabia dientes","348":"rabia dientes 2","340":"esfuerzo dientes","350":"esfuerzo dientes 2","256":"ojos abiertos","252":"ojos abiertos 2","288":"ojos de susto"}
K=os.environ.get('K');keys=K.split(',') if K else list(C)
R=375;b=1.3*R;cells=''
for n in keys:
    p=C[n];cx,cy,r=H[n];im=cv2.imread(f'p{n}.png');pad=cv2.copyMakeBorder(im,400,400,400,400,cv2.BORDER_REPLICATE)
    x0,y0=int(cx-1.3*r)+400,int(cy-1.3*r)+400;w=int(2.6*r);cr=cv2.resize(pad[y0:y0+w,x0:x0+w],(300,300),interpolation=cv2.INTER_CUBIC)
    u=base64.b64encode(cv2.imencode('.jpg',cr)[1]).decode()
    svg=f'<svg width="300" height="300" viewBox="{590-b} {775-b} {2*b} {2*b}"><defs><linearGradient id="g{n}" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#f3ead8"/><stop offset="1" stop-color="#b9d3ea"/></linearGradient></defs><rect x="0" y="0" width="2000" height="2000" fill="#6f8fb0"/><circle cx="590" cy="775" r="375" fill="url(#g{n})" stroke="#1a1414" stroke-width="26"/><path d="{p}" fill="#1a1414" fill-rule="evenodd"/></svg>'
    cells+=f'<div class="c"><b>{NM.get(n,n)}</b><img src="data:image/jpeg;base64,{u}">{svg}</div>'
cols=int(os.environ.get('COLS','6'))
open(sys.argv[1],'w').write(f'<html><head><meta charset="utf-8"></head><body style="margin:0;background:#222;font:20px sans-serif;color:#fff"><div style="display:inline-grid;grid-template-columns:repeat({cols},310px);gap:6px;padding:6px">{cells}</div><style>.c{{display:flex;flex-direction:column}}.c img,.c svg{{width:300px;height:300px;display:block;margin-bottom:4px}}</style></body></html>')
