import sys; p='escenas110_c.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
exec(sys.stdin.read()); open(p,'w').write(s)
