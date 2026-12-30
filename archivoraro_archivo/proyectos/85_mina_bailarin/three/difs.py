import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2])); L=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
L=sorted(set(L)|set(eval(sys.argv[3]) if len(sys.argv)>3 else []))
print(','.join(map(str,L)))
