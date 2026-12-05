import os,importlib.util
from playwright.sync_api import sync_playwright
spec=importlib.util.spec_from_file_location('g','gen-v50.py')
src=open('gen-v50.py').read().split("\nT=[")[0]
ns={};exec(src,ns)
ST=[("mon","ai_klocka_1715_kok_1.jpg","Läxan blev nej.","Pennan försvinner."),
("tis","ai_friktion_03.jpg","Kvällsknep:","Lägg en filt över stolen."),
("ons","ai_kok_02.jpg","Vad sa ditt barn","när läxan blev nej?"),
("tor","ai_mobil_01.jpg","Ny karusell:","Ja, det är ett spel."),
("fre","ai_kok_09.jpg","Före eller efter","mellanmålet?"),
("lor","ai_foralder_03.jpg","Vad sa ditt barn","när läxan blev nej?"),
("son","ai_mobil_03.jpg","Ja, det är ett spel.","Ett lugnt spel.")]
out='../stories/2026-12-07_v50';os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    for d,ph,l1,l2 in ST:
        h=ns['page'](1,1,ph,l1,l2,last=False,H=1920,top=260)
        h=h.replace('<div class="cnt">1/1</div>','')
        open(f'{out}/s.html','w').write(h);pg.goto(f'file://{os.path.abspath(out)}/s.html');pg.wait_for_timeout(500)
        pg.screenshot(path=f'{out}/{d}.jpg',type='jpeg',quality=92)
    b.close()
os.remove(f'{out}/s.html')
