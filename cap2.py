import http.server,threading,functools,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8142),functools.partial(H,directory='/home/claude/folhamimeo'));threading.Thread(target=srv.serve_forever,daemon=True).start()
P='http://127.0.0.1:8142/professores/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1300,'height':1400},device_scale_factor=2);g.on('pageerror',lambda e:print('ERRO',e))
    def c(n,sel='.folha',i=0):g.wait_for_timeout(450);g.locator(sel).nth(i).screenshot(path=f'cap/{n}.png')
    g.goto(P+'etiquetas-escolares');g.wait_for_timeout(500);g.fill('#nomes','Sofia Martins');g.click('[data-d=flor]');g.click('[data-k=Rosa]');g.select_option('#que','lap');c('lapis')
    g.select_option('#que','kit');g.select_option('#letra','c');g.click('[data-d=gato]');g.click('[data-k=Roxo]');g.fill('#nomes','Lara Alves');c('kitc')
    g.goto(P+'caca-palavras');g.wait_for_timeout(400);g.click('#temas button:has-text("Animais")');c('caca_ani');g.click('#temas button:has-text("Folclore")');c('caca_folc')
    g.goto(P+'bingo');g.wait_for_timeout(400);g.click('#temas button:has-text("Sílabas")');c('bingo_sil')
    g.goto(P+'calendario-2027');g.select_option('#que','meses');c('cal_fev',i=1);c('cal_mar',i=2)
    g.goto(P+'nota-por-acertos');c('nota')
    g.goto(P+'tabuada');g.wait_for_timeout(300);print(g.eval_on_selector_all('#tipo option','e=>e.map(x=>x.value+"="+x.textContent)'));g.select_option('#tipo','m');c('tab_m')
    g.goto(P+'nome-pontilhado');g.fill('#nomes','Davi');c('davi')
