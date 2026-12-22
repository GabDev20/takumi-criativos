import sys,pymupdf
from PIL import Image
d=pymupdf.open(sys.argv[1]); ps=[int(x) for x in sys.argv[3].split(',')]; ims=[]
for p in ps:
    x=d[p-1].get_pixmap(dpi=int(sys.argv[4]) if len(sys.argv)>4 else 75); ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
c=min(4,len(ims)); w,h=ims[0].size; r=-(-len(ims)//c); s=Image.new('RGB',(c*(w+8),r*(h+8)),'gray')
for i,m in enumerate(ims): s.paste(m,((i%c)*(w+8),(i//c)*(h+8)))
s.save(sys.argv[2])
