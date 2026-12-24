import sys,glob
from PIL import Image
sat=[]
for i in sys.argv[2:]:
    ims=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'/home/claude/is/{i}/s-*.png'))]
    ims=[x.resize((390,int(x.height*390/x.width))) for x in ims]
    sat.append(ims)
h=sat[0][0].height; o=Image.new('RGB',(390*max(map(len,sat)),h*len(sat)),(120,120,120))
for r,ims in enumerate(sat):
    for c,x in enumerate(ims): o.paste(x,(c*390,r*h+ (2 if r else 0)))
o.save(sys.argv[1])
