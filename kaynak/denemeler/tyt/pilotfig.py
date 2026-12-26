# 1 kitaplık
k=9; X=70; Y0=250
cols=['#1e3fd8','#ff8a1f','#1FA463','#7c5cd6','#d9544d']
b=rc(X-12,Y0,36*k+24,12,'#d9b98c','#8a6a3c',1.5,2)+rc(X-12,8,12,Y0-8,'#e8cfa8','#8a6a3c',1.5)+rc(X+36*k,8,12,Y0-8,'#e8cfa8','#8a6a3c',1.5)
for i in range(4):
    x=X+i*27; b+=rc(x,Y0-216,27,216,cols[i],'#fff',1.5,3)+rc(x+5,Y0-190,17,34,'#fff','none',0,2)+ln(x+4,Y0-22,x+23,Y0-22,'#fff',2)
for i in range(5):
    y=Y0-27*(i+1); b+=rc(X+108,y,216,27,cols[(i*2+1)%5],'#fff',1.5,3)+rc(X+134,y+5,34,17,'#fff','none',0,2)+ln(X+302,y+4,X+302,y+23,'#fff',2)
b+=ln(X+108,Y0-216,X+270,Y0-216,GR,1.3,'5 4')+dim(X+240,Y0-216,X+240,Y0-135,'9 cm',30,5)+dim(X,Y0+28,X+324,Y0+28,'36 cm',0,20)
f1=svg(460,304,b)
# 2 fırın
x=lambda m:70+m*28; y=lambda p:226-p
b=''.join(ln(70,y(p),x(13),y(p),'#dfe4f5',1) for p in (20,140,200))
b+=pg([(x(0),226),(x(0),y(20)),(x(6),y(140)),(x(12),y(200)),(x(12),226)],TA,'none',0)+ln(70,226,x(13.4),226)+ln(70,226,70,14)
for m,p in ((6,140),(12,200)): b+=ln(x(m),226,x(m),y(p),GR,1.3,'5 4')
b+=path(f'M{x(0)} {y(20)}L{x(6)} {y(140)}L{x(12)} {y(200)}',s=T,k=4)+''.join(ci(x(m),y(p),5,'#fff',T,3) for m,p in ((0,20),(6,140),(12,200)))
b+=''.join(tx(62,y(p)+5,p,13,'#222','end') for p in (20,140,200))+''.join(tx(x(m),245,m,13,'#222') for m in (0,6,12))+tx(82,16,'Sıcaklık (°C)',13,L,'start')+tx(x(13.4)+30,245,'Süre (dk)',13,L)
f2=svg(530,252,b)
# 3 fiyat levhası
rows=[('1 – 50. sayfalar','2 TL'),('51 – 100. sayfalar','1,5 TL'),('101. sayfa ve sonrası','1 TL')]
b=ln(110,2,150,30,GR,2)+ln(330,2,290,30,GR,2)+rc(20,28,400,186,'#fffaf3','#8a6a3c',4,10)+tx(220,62,'FOTOKOPİ',20,L)+tx(220,84,'Bir sayfanın ücreti',12.5,'#555',w=400)
for i,(p,q) in enumerate(rows):
    yy=118+i*34; b+=tx(48,yy,p,15,'#222','start',400)+tx(392,yy,q,17,G,'end')+(ln(44,yy+11,396,yy+11,'#ead9bd',1.2) if i<2 else '')
f3=svg(440,220,b)
# 4 katlanır sehpa  (tabla 40, ayak 60, yükseklik 75, kesişim 45, tel raf 30)
s=3.2; O=250; yb=258; P=lambda a,hh:(O+a*s,yb-hh*s)
b=ln(70,yb,430,yb,'#777',2)+''.join(ln(80+i*20,yb,72+i*20,yb+8,'#aaa',1.2) for i in range(18))
for sg in(1,-1): b+=ln(*P(-30*sg,0),*P(20*sg,75),'#8a6a3c',8)
b+=rc(O-28*s,yb-75*s-12,56*s,12,'#d9b98c','#8a6a3c',1.5,4)
b+=ln(*P(-10,30),*P(10,30),M,5)+ci(*P(0,45),5,'#fff',L,2)
b+=dim(O-30*s,yb+24,O+30*s,yb+24,'60 cm',0,19)+dim(O-20*s,yb-75*s+14,O+20*s,yb-75*s+14,'40 cm',0,19)
b+=dim(O+44*s,yb,O+44*s,yb-75*s,'75 cm',32,5)+dim(O-12*s-0,yb,O-12*s,yb-30*s,'',0,0) if 0 else dim(O+44*s,yb,O+44*s,yb-75*s,'75 cm',32,5)
b+=ln(*P(-10,30),*P(-40,30),GR,1.3,'5 4')+dim(O-40*s,yb,O-40*s,yb-30*s,'30 cm',-32,5)+tx(O,yb-30*s+20,'?',16,M)
f4=svg(500,306,b)
