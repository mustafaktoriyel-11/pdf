"""Yazılı konu özeti ortak düzeni (9-12): tahta, sira, sayfa_, yaz_."""
from fractions import Fraction as Q

def tahta(baslik,*sat,sek=''):
    ic=''.join(f'<div class="is">{a}</div><div class="ac">{b}</div>' for a,b in sat)
    return f'<div class="tahta"><b class="tb">{baslik}</b>{sek}<div class="tg">{ic}</div></div>'
def sira(*sc,sek='',sekiller=('','','')):
    assert len(sc)==3
    s=''.join(f'<div class="sr"><div class="so"><b>{i}.</b> {q}<span class="cev">Cevap: {c}</span></div><div class="ab">'
              +(f'<div class="ss">{f}</div>' if f else '')+'<div class="alan"></div></div></div>' for i,((q,c),f) in enumerate(zip(sc,sekiller),1))
    return f'<div class="sira"><b class="sb">Sıra sende</b>{sek}<div class="sl">{s}</div></div>'
def sayfa_(no,ad,kural,sekil,t1,t2,neden,hata_,s):
    sk=f'<div class="sekil">{sekil}</div>' if sekil else ''
    return (f'<section class="pg{" ilk" if no==1 else ""}"><div class="bas">{no}. {ad}</div><div class="govde"><div class="kural">{kural}</div>{sk}'
            f'<div class="iki">{t1}{t2}</div><div class="neden"><b>Neden?</b> {neden}</div><div class="hat"><b>Sık hata:</b> {hata_}</div>{s}</div></section>')
CSS=CSS_OZET+'''
.pg{height:962px;display:flex;flex-direction:column;break-before:page;border:1px solid var(--kenar);border-radius:12px;overflow:hidden}
.pg.ilk{height:790px;break-before:auto}
.pg>.bas{background:var(--mavi);color:#fff;font-weight:700;font-size:17px;padding:7px 14px;flex:none}
.govde{flex:1;min-height:0;display:flex;flex-direction:column;gap:8px;padding:9px 12px}
.pg .kural{font-size:16px;font-weight:700;color:var(--lacivert);text-align:center;margin:0}
.sekil{display:flex;justify-content:center;align-items:center}.sekil svg{max-width:100%;max-height:170px;height:auto}
.iki{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tahta{background:#fff;border:1px solid var(--kenar);border-radius:10px;padding:8px 10px}
.tb{display:block;color:var(--lacivert);font-size:13px;margin-bottom:6px}.tahta svg{display:block;margin:0 auto 4px;max-height:105px;width:auto}
.tg{display:grid;grid-template-columns:auto auto;gap:7px 12px;align-items:center;justify-content:start}
.is{font-size:14.5px;font-weight:700;color:#111;white-space:nowrap}.ac{font-size:11.5px;color:var(--mavi)}
.neden,.hat{font-size:12px;text-align:center}.neden b{color:var(--mavi)}.hat b{color:#d02a2a}
.sira{flex:1;display:flex;flex-direction:column;min-height:130px;border-top:2px solid var(--mavi);padding-top:5px}
.sb{color:var(--mavi);font-size:14px}.sl{flex:1;display:flex;flex-direction:column;gap:5px}
.sr{flex:1;display:flex;flex-direction:column}.so{display:flex;gap:6px;font-size:13px;align-items:center}
.cev{margin-left:auto;transform:rotate(180deg);font-size:10.5px;color:#5a628f;white-space:nowrap}
.alan{flex:1;min-height:30px;border:1px dashed var(--kenar);border-radius:8px;margin-top:3px;background:#fff radial-gradient(#c3c8dc 1px,transparent 1.2px) 0 0/18px 18px}
.uclu{display:flex;justify-content:space-around;align-items:flex-end;text-align:center;font-size:13px}.mg b{display:block;margin-top:3px}.sekil .uclu{width:100%}.sekil svg{max-height:165px}.ab{flex:1;display:flex;gap:8px;align-items:stretch}.ab .alan{flex:1}.ss{width:220px;display:flex;align-items:center;justify-content:center}.ss svg{max-width:100%;max-height:96px;height:auto;width:auto}.sekil.buyuk svg{max-height:245px}.pg.ilk .sekil svg{max-height:92px}.pg.ilk .ss svg{max-height:82px}.pg.ilk .tahta svg{max-height:80px}'''
def yaz_(yol,sinif,ders,qr,altlar,P):
    H=('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'+f'<meta name="ust-yazi" content="{sinif}. Sınıf {ders} • Konu Özeti">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{qr}/"><link rel="stylesheet" href="../sablon.css">'
     f'<title>{sinif}. Sınıf {ders} 1. Dönem 2. Yazılı – Konu Özeti</title><style>{CSS}</style></head><body>'
     f'<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>{sinif}. Sınıf {ders}<br>1. Dönem 2. Yazılı – Konu Özeti</h1>'
     f'<div class="alt">{altlar}</div></div></div>'+''.join(P)+'</body></html>')
    open(yol,'w',encoding='utf-8').write(H)
