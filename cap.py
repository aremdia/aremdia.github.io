import http.server,threading,functools,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8141),functools.partial(H,directory='/home/claude/folhamimeo'));threading.Thread(target=srv.serve_forever,daemon=True).start()
os.makedirs('/tmp/cap',exist_ok=True);B='http://127.0.0.1:8141/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1300,'height':1400},device_scale_factor=2)
    def c(n,sel='.folha',i=0):g.locator(sel).nth(i).screenshot(path=f'/tmp/cap/{n}.png')
    P=B+'professores/';g.goto(P+'etiquetas-escolares');g.wait_for_timeout(600);c('kit')
    for n,t,d,k in(('Helena','1º ano B','flor','Rosa'),('Miguel','3º ano A','foguete','Laranja'),('Alice Lima','2º ano A','gato','Roxo'),('Théo','Pré II','planeta','Verde'),('Laura','4º ano C','coracao','Azul')):
        g.fill('#nomes',n);g.fill('#turma',t);g.click(f'[data-d={d}]');g.click(f'[data-k={k}]');g.wait_for_timeout(400);c('et_'+n.split()[0],'.etq>svg')
    g.goto(P+'lista-de-chamada');g.fill('#nomes','Ana Beatriz\nArthur\nBernardo\nCecília\nDavi\nEloá\nGael\nHeitor\nHelena\nIsabela\nJoão Miguel\nLaura\nLívia\nLorenzo\nMaria Clara\nMatheus\nNoah\nPedro\nRavi\nSofia\nTheo\nValentina');g.wait_for_timeout(400);c('chamada')
    g.goto(P+'calendario-2027');g.wait_for_timeout(500);c('cal')
    g.goto(P+'caca-palavras');g.wait_for_timeout(500);c('caca');c('caca2',i=1)
    g.goto(P+'nome-pontilhado');g.fill('#nomes','Beatriz');g.wait_for_timeout(500);c('nome');g.select_option('#tipo','cursiva');g.wait_for_timeout(300);c('nomec')
    g.goto(P+'bingo');g.wait_for_timeout(500);c('bingo');g.goto(P+'tabuada');g.wait_for_timeout(500);c('tab')
    for k in('doces/xicaras-em-gramas','doces/ovos-de-pascoa','doces/','doces/docinhos-por-lata'):
        g.goto(B+k);g.wait_for_timeout(500);g.screenshot(path='/tmp/cap/pg_'+k.replace('/','_')+'.png',full_page=True)
