# ed.py — cambia un boceto entero de boc94.py: shot(nombre, línea nueva)
def shot(name,new):
    b=open('boc94.py').read(); i=b.index(f'"{name}"'); i=b.rindex("\n",0,i)+1; j=b.index("\n",i); open('boc94.py','w').write(b[:i]+new.strip()+b[j:])
def rep(a,c):
    b=open('boc94.py').read(); assert a in b,a[:70]; open('boc94.py','w').write(b.replace(a,c))
