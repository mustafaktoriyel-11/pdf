import fitz,cv2,numpy as np,sys,glob,collections
from concurrent.futures import ProcessPoolExecutor
def oku(pg,z=200):
    p=pg.get_pixmap(dpi=z); im=np.frombuffer(p.samples,np.uint8).reshape(p.h,p.w,p.n)[:,:,:3].copy(); d=cv2.QRCodeDetector()
    for c in (im[-int(.12*p.h):],im):
        r=d.detectAndDecode(cv2.resize(c,None,fx=2,fy=2) if len(c)<p.h else c)[0]
        if r: return r
    return ''
def f(p):
    d=fitz.open(p); r=[]
    for i in ([0,1,len(d)-1] if len(d)>1 else [0]):
        x=oku(d[i])
        if x: return p,x
    return p,''
if __name__=='__main__':
    for p in ("Sayma Yontemleri Konu Anlatimi.pdf","Sayma Yontemleri Test.pdf"):
        d=fitz.open('/home/claude/ders/'+p); print(p,len(d),[oku(x) for x in d])
    L=sorted(glob.glob('/home/claude/pdf/dosya/**/*.pdf',recursive=True))
    with ProcessPoolExecutor(2) as ex: R=list(ex.map(f,L))
    y=[p.split('dosya/')[1] for p,x in R if not x]; print(len(L),'dosya; QR yok:',len(y)); print('\n'.join(y))
    print(collections.Counter('/'.join(x.split('/')[:4]) for _,x in R if x))
