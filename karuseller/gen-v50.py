import json,sys,os
from playwright.sync_api import sync_playwright
P='/tmp/claude-0/build/public/'
def page(i,n,photo,l1,l2,last=False,pos='50% 50%',H=1350,top=300):
    css=f"""
@font-face{{font-family:F;font-weight:600;src:url({P}fredoka-600.woff2)}}
@font-face{{font-family:I;font-weight:600;src:url({P}inter-600.woff2)}}
@font-face{{font-family:I;font-weight:500;src:url({P}inter-500.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:hsl(350 35% 97%)}}
.ph{{position:absolute;inset:0;background:url({P}{photo}) {pos}/cover}}
.card{{position:absolute;left:72px;right:72px;top:{top}px;background:#fff;border-radius:22px;padding:48px 52px;box-shadow:0 4px 20px hsl(270 20% 85%/.3)}}
.l1{{font:600 80px/1.1 F;color:hsl(236 63% 16%)}}.l2{{font:600 64px/1.12 F;color:hsl(268 51% 54%);margin-top:14px}}
.cnt{{position:absolute;right:72px;top:80px;background:#fff;border-radius:999px;padding:10px 24px;font:600 30px I;color:hsl(236 63% 16%)}}
.url{{position:absolute;left:72px;bottom:110px;background:#fff;border-radius:999px;padding:14px 30px;font:600 34px I;color:hsl(236 63% 16%)}}
.pill{{margin-top:50px;display:inline-block;background:hsl(236 63% 16%);color:#fff;font:600 40px I;padding:26px 48px;border-radius:999px}}
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px;background:hsl(273 60% 95%)}}
.end img{{height:230px;margin-bottom:50px}}
"""
    if last:
        body=f'<div class="end"><img src="{P}heroworks-logo.svg"><div class="l1">{l1}</div><div class="l2">{l2}</div><div class="pill">Starta gratis · heroworks.se</div></div><div class="cnt">{i}/{n}</div>'
    else:
        body=f'<div class="ph"></div><div class="card"><div class="l1">{l1}</div>'+(f'<div class="l2">{l2}</div>' if l2 else '')+f'</div><div class="cnt">{i}/{n}</div><div class="url">heroworks.se</div>'
    return f'<html><head><meta charset=utf-8><style>{css}</style></head><body>{body}</body></html>'
def build(name,slides,H=1350,top=300):
    os.makedirs(name,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':H})
        n=len(slides)
        for k,s in enumerate(slides,1):
            open(f'{name}/s.html','w').write(page(k,n,*s[:4],last=(k==n),H=H,top=top))
            pg.goto(f'file://{os.path.abspath(name)}/s.html');pg.wait_for_timeout(500)
            pg.screenshot(path=f'{name}/{k:02d}.jpg',type='jpeg',quality=92)
        b.close()

T=[("ai_klocka_1715_kok_1.jpg","Läxan blev nej.","Det här händer sen."),
("ai_hander_01.jpg","1. Pennan försvinner.",""),
("ai_kok_09.jpg","2. Vatten. Toalett.","Vatten igen."),
("ai_bakifran_03.jpg","3. ”Jag ska bara…”",""),
("ai_kok_02.jpg","4. Förhandlingen","om vilken uppgift som är först."),
("ai_lugn_01.jpg","5. Klockan står still.","Sen börjar någon ändå."),
("x","Spara. Skicka till den","som känner igen det.")]
J=[("ai_mobil_01.jpg","Ja, det är ett spel.","Ett lugnt spel."),
("ai_laxblad_kvallsljus_1.jpg","Det vi har:","Läxan från bladet."),
("ai_mobil_fotar_laxblad_1.jpg","1. Foto på läxan.","Appen gör den till steg."),
("ai_mobil_03.jpg","2. Ett steg i taget.","Uppgiften är rubriken."),
("ai_friktion_01.jpg","Det vi aldrig har:","Nedräkningar."),
("ai_lugn_01.jpg","Ingen jämförelse","mellan barn."),
("x","Spara. Skicka till en","förälder som behöver det.")]
build('2026-12-08_v50-tis',T);build('2026-12-10_v50-tor',J)
ST=[("ai_klocka_1715_kok_1.jpg","Läxan blev nej.","Pennan försvinner."),
("ai_friktion_03.jpg","Kvällsknep:","Lägg en filt över stolen."),
("ai_kok_02.jpg","Vad sa ditt barn","när läxan blev nej?"),
("ai_mobil_01.jpg","Ny karusell:","Ja, det är ett spel."),
("ai_kok_09.jpg","Före eller efter","mellanmålet?"),
("ai_foralder_03.jpg","Vad sa ditt barn","när läxan blev nej?"),
("ai_mobil_03.jpg","Ja, det är ett spel.","Ett lugnt spel.")]
