# v51: karuseller (1080x1350, annonsmallens båge: 1 krok, 2–3 vändning, 4–5 lösning, 6 slutkort) och Stories (1080x1920).
# Kör: P=<mapp med fredoka-600.woff2, inter-500/600.woff2, heroworks-logo.svg och foton/> python3 gen-v51.py
import os
from playwright.sync_api import sync_playwright
P=os.environ.get('P','/tmp/build/public/')
CSS=f"""
@font-face{{font-family:F;font-weight:600;src:url({P}fredoka-600.woff2)}}
@font-face{{font-family:F;font-weight:500;src:url({P}fredoka-500.woff2)}}
@font-face{{font-family:I;font-weight:600;src:url({P}inter-600.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{position:relative;overflow:hidden;background:hsl(350 35% 97%)}}
.ph{{position:absolute;inset:0;background-size:cover}}
.card{{position:absolute;left:72px;right:72px;background:#fff;border-radius:22px;padding:44px 52px;box-shadow:0 4px 20px hsl(270 20% 85%/.3)}}
.s{{font:500 50px/1.1 F;color:hsl(300 13% 32%);margin-bottom:8px}}
.k{{font:600 88px/1.08 F;color:hsl(236 63% 16%)}}
.l1{{font:600 76px/1.12 F;color:hsl(236 63% 16%)}}.l2{{font:600 66px/1.12 F;color:hsl(268 51% 54%);margin-top:10px}}
.cnt{{position:absolute;right:72px;top:80px;background:#fff;border-radius:999px;padding:10px 24px;font:600 30px I;color:hsl(236 63% 16%)}}
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:hsl(350 35% 97%)}}
.end img{{height:250px;margin-bottom:46px}}.end .t{{font:600 78px/1.1 F;color:hsl(236 63% 16%)}}
.pill{{margin-top:52px;background:hsl(236 63% 16%);color:#fff;font:600 40px I;padding:26px 48px;border-radius:999px}}
"""
def html(H,top,photo,pos,kind,a='',b='',n=None,tot=None):
    cnt=f'<div class="cnt">{n}/{tot}</div>' if n else ''
    if kind=='end':
        body=f'<div class="end"><img src="{P}heroworks-logo.svg"><div class="t">Gratis för barnet.<br>Åk 1–3.</div><div class="pill">Starta gratis · heroworks.se</div></div>{cnt}'
    else:
        ph=f'<div class="ph" style="background-image:url({P}{photo});background-position:{pos}"></div>'
        inner=f'<div class="s">{a}</div><div class="k">{b}</div>' if kind=='krok' else f'<div class="l1">{a}</div><div class="l2">{b}</div>'
        body=f'{ph}<div class="card" style="top:{top}px">{inner}</div>{cnt}'
    return f'<html><head><meta charset=utf-8><style>body{{width:1080px;height:{H}px}}{CSS}</style></head><body>{body}</body></html>'
def shoot(pg,path,h):
    open('/tmp/_s.html','w').write(h);pg.goto('file:///tmp/_s.html');pg.wait_for_timeout(600)
    pg.screenshot(path=path,type='jpeg',quality=92)
TIS=("ai_lugn_01.jpg",[('krok',"När ett barn säger","”Det blir fel hela tiden.”"),('v',"Det betyder oftast","att varje fel känns stort."),('v',"Ett fel säger inte","vad barnet kan."),('v',"Heroworks visar","ett steg i taget."),('v',"Barnet gör läxan","som ett lugnt spel."),('end','','')])
TOR=("ai_kok_02.jpg",[('krok',"När ett barn säger","”Jag är trött.”"),('v',"Efter en hel skoldag","är orken slut."),('v',"Det handlar inte om vilja.","Huvudet är fullt."),('v',"Heroworks gör","läxan mindre."),('v',"Ett litet steg.","Sedan ett till."),('end','','')])
ST=[("mon","ai_friktion_03.jpg",'krok',"När ett barn säger","”Det är för mycket.”"),
("tis","ai_kok_09.jpg",'v',"Heroworks visar ett steg.","Resten väntar."),
("ons","ai_kok_02.jpg",'v',"Vad sa ditt barn","när läxan blev nej?"),
("tor","ai_lugn_01.jpg",'v',"Ny karusell:","”Jag är trött.”"),
("fre","ai_kok_09.jpg",'v',"Läxan före eller efter","middagen?"),
("lor","ai_foralder_03.jpg",'v',"Vad sa ditt barn","när läxan blev nej?"),
("son","ai_mobil_03.jpg",'v',"Ja, det är ett spel.","Ett lugnt spel.")]
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
        for name,(ph,sl) in (('2026-12-15_v51-tis',TIS),('2026-12-17_v51-tor',TOR)):
            os.makedirs(name,exist_ok=True)
            for i,(k,a,c) in enumerate(sl,1):
                shoot(pg,f'{name}/{i:02d}.jpg',html(1350,300,ph,'50% 50%',k,a,c,i,len(sl)))
        pg=b.new_page(viewport={'width':1080,'height':1920})
        os.makedirs('../stories/2026-12-14_v51',exist_ok=True)
        for d,ph,k,a,c in ST:
            shoot(pg,f'../stories/2026-12-14_v51/{d}.jpg',html(1920,300,ph,'50% 50%',k,a,c))
        b.close()
