import sys
from PIL import Image
o,w=sys.argv[1],int(sys.argv[2]);n=sys.argv[3:]
I=[Image.open(k).convert('RGB') for k in n];I=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in I]
W=Image.new('RGB',(len(n)*(w+8)-8,max(i.height for i in I)),'#17181d')
for k,i in enumerate(I): W.paste(i,(k*(w+8),0))
W.save(o,quality=90)
