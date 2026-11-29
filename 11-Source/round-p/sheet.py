# usage: python3 sheet.py in.png out.png columns maxw
import sys
from PIL import Image
im=Image.open(sys.argv[1]); n=int(sys.argv[3]); mw=int(sys.argv[4]) if len(sys.argv)>4 else 1900
W,H=im.size; h=(H+n-1)//n; gap=max(20,W//20)
out=Image.new('RGB',(W*n+gap*(n-1),h),(70,70,70))
for i in range(n): out.paste(im.crop((0,i*h,W,min(H,(i+1)*h))),(i*(W+gap),0))
out.thumbnail((mw,mw)); out.save(sys.argv[2]); print(out.size)
