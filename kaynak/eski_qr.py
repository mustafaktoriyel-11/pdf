import fitz,sys,glob,re,base64
sys.path.insert(0,'/home/claude/pdf/kaynak'); from qr_tara import oku
K='/home/claude/pdf/kaynak'; src=open(K+'/bas.py').read(); g={}; exec('import base64\n'+src[src.index('def qr_svg'):src.index("m = re.search")],g)
import cv2,numpy as np
def ok2(x):
    H=x.rect.height; p=x.get_pixmap(dpi=400,clip=fitz.Rect(326,H-34,366,H)); im=np.frombuffer(p.samples,np.uint8).reshape(p.h,p.w,p.n)[:,:,:3].copy()
    for s in(.6,1,1.5,2,2.5,3):
        r=cv2.QRCodeDetector().detectAndDecode(cv2.copyMakeBorder(cv2.resize(im,None,fx=s,fy=s),40,40,40,40,cv2.BORDER_CONSTANT,value=(255,)*3))[0]
        if r: return r
    return ''
for f in sorted(glob.glob('dosya/9/*-1-yazili-*')+glob.glob('dosya/10/*-1-yazili-*')+glob.glob('dosya/11/*-1-yazili-*')):
    i=f.split('/')[-1][:-4]; svg=base64.b64decode(g['qr_svg'](f'https://pdf.mustafaktoriyel.com/k/{i}/').split(',',1)[1]); q=fitz.open('pdf',fitz.open('svg',svg).convert_to_pdf())
    d=fitz.open(f); n=len(d); t=[x.get_text() for x in d]
    for x in d:
        w=[b for b in x.get_text('words') if b[1]>x.rect.height-45]; y=min(b[1] for b in w if b[4].startswith('Sayfa')); H=x.rect.height
        r=fitz.Rect(332,H-29.5,360,H-1.5); assert not [b for b in w if fitz.Rect(b[:4]).intersects(fitz.Rect(150,H-30,365,H))],w
        x.draw_rect(fitz.Rect(330.5,H-31,361.5,H-.5),color=None,fill=(1,1,1)); x.show_pdf_page(r,q,0); x.insert_font('dj','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); s='Sınıfta çoğaltıp dağıtabilirsiniz • mustafaktoriyel.com'
        L=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf').text_length(s,6); x.insert_text((328-L,max(b[3] for b in w if b[4].startswith('Sayfa'))-1.6),s,fontname='dj',fontsize=6,color=(.29,.32,.5))
    o=f'/home/claude/ders/eski/{i}.pdf'; d.subset_fonts(); d.save(o,garbage=4,deflate=True); e=fitz.open(o); print(i,n,len(e),{ok2(x) for x in e},all(a[:200]==b.get_text()[:200] for a,b in zip(t,e)))
