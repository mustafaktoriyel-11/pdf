"""Kitapçıktaki karekodu denemenin kendi yazısına çevirir, PDF başlığını yazar. Çıktı: dosya/ayt/<id>.pdf ve kapak/<id>.webp"""
import fitz,segno,io,os,sys,subprocess
K=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(K)); H=sys.argv[1] if len(sys.argv)>1 else KOK
for a in('dosya/ayt','kapak'): os.makedirs(f'{H}/{a}',exist_ok=True)
for n in (1,2,3):
    i=f'ayt-matematik-deneme-{n}'; d=fitz.open(f'{K}/{i}.pdf'); u=f'https://www.mustafaktoriyel.com/2026/12/ayt-matematik-denemesi-{n}.html'
    q=segno.make(u,error='m',boost_error=False); b=io.BytesIO(); q.save(b,kind='png',scale=12,border=0,dark='#0b1a78'); X=72/105
    for p in d:
        r=fitz.Rect(752.5*X,17.5*X,815.5*X,80.5*X); p.draw_rect(r,color=None,fill=(1,1,1),overlay=True); r2=fitz.Rect(754*X,19*X,814*X,79*X); p.insert_image(r2,stream=b.getvalue()); p.insert_link(dict(kind=fitz.LINK_URI,**{'from':r2},uri=u))
    d.set_metadata({'title':f'AYT Matematik Denemesi {n} – mustafaktoriyel.com','author':'Mustafa Gökdemir'})
    d.save(f'{H}/dosya/ayt/{i}.pdf',garbage=4,deflate=True)
    subprocess.run(['pdftoppm','-f','1','-l','1','-r','60','-png','-singlefile',f'{H}/dosya/ayt/{i}.pdf',f'/tmp/{i}'],check=True)
    from PIL import Image; Image.open(f'/tmp/{i}.png').convert('RGB').save(f'{H}/kapak/{i}.webp',quality=80); print(i,d.page_count,q.designator,os.path.getsize(f'{H}/dosya/ayt/{i}.pdf')//1024,'KB')
