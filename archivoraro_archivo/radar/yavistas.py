# FILTRO OBLIGATORIO antes de enseñar: python3 yavistas.py ID ID…   o   … | python3 yavistas.py
# Dice si un enlace ya está apuntado en las notas (enseñado, rechazado, hecho o descartado) y en qué línea.
import re,sys,glob,os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
F=glob.glob(B+'/.claude/skills/archivoraro/references/*.md')+[B+'/archivoraro_archivo/CONTEXTO.md']+glob.glob(B+'/archivoraro_archivo/radar/informes/*.md')+[f for e in ('md','txt') for f in glob.glob(B+'/archivoraro_archivo/textos/**/*.'+e,recursive=True)]
V={}
for f in F:
    for n,l in enumerate(open(f,errors='ignore'),1):
        for m in re.finditer(r'(?:\[|shorts/|v=|[ ,(`])([A-Za-z0-9_-]{11})(?=[\],)` .\n])',l): V.setdefault(m[1],(os.path.basename(f),n,l.strip()[:150]))
if __name__=='__main__':
    ids=sys.argv[1:] or re.findall(r'(?<![\w-])[\w-]{11}(?![\w-])',sys.stdin.read())
    for i in ids: print('YA VISTA' if i in V else 'nueva   ',i,*V.get(i,''))
