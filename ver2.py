import pin,os
from playwright.sync_api import sync_playwright
os.makedirs('/tmp/l2',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1000,'height':1500})
    for i,(a,l,u,t,d,h) in enumerate(pin.L2):
        assert len(t)<=100 and len(d)<=500 and os.path.exists(pin.F+u+'.html')
        open('/tmp/pin.html','w').write('<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8">'+pin.CSS+h);pg.goto('file:///tmp/pin.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(250)
        print(a,pg.evaluate("()=>[document.querySelector('p').getBoundingClientRect().bottom|0,[...document.querySelectorAll('.fo,table')].map(x=>x.getBoundingClientRect().top|0)]"))
        pg.screenshot(path=f'/tmp/l2/{i}.jpg',type='jpeg',quality=88)
