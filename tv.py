import http.server,threading,functools,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8131),functools.partial(H,directory='/home/claude/folhamimeo'));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8131/professores/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in ('','etiquetas-escolares','lista-de-chamada'):
        for w,s in((375,'light'),(375,'dark'),(1200,'light')):
            g=b.new_page(viewport={'width':w,'height':900},color_scheme=s);g.on('pageerror',lambda e:print('ERRO',k,e));g.goto(B+k);g.wait_for_timeout(600);g.screenshot(path=f'/tmp/v_{k or "home"}_{w}{s}.png',full_page=True)
    g=b.new_page(viewport={'width':1200,'height':900});g.on('pageerror',lambda e:print('ERRO',e));g.goto(B+'etiquetas-escolares');g.wait_for_timeout(500)
    P=lambda n:g.pdf(path=f'/tmp/v_{n}.pdf',prefer_css_page_size=True)
    P('kit');g.fill('#nomes','Ana\nMaria Eduarda Gonçalves de Albuquerque\nJoão Guilherme');g.fill('#escola','Escola Municipal Professora Maria da Conceição');g.wait_for_timeout(400);P('kit3')
    for q in('cad','liv','lap','tur'):g.select_option('#que',q);P(q)
    g.select_option('#letra','c');g.click('[data-d=gato]');g.click('[data-k="Preto e branco"]');P('curs')
    print('fora da etiqueta:',g.evaluate('''()=>{let r=[];for(const q of['kit','cad','liv','lap']){$('que').value=q;for(const l of 'bc'){$('letra').value=l;go();document.querySelectorAll('.etq>svg').forEach(s=>{const a=s.getBoundingClientRect();s.querySelectorAll('text').forEach(t=>{const c=t.getBoundingClientRect();if(c.right>a.right-1||c.bottom>a.bottom+3||c.top<a.top-3)r.push(q+l+t.textContent)})})}}return [...new Set(r)]}'''))
    g.goto(B+'lista-de-chamada')
    print(g.text_content('#av'));P('ch')
    n='\n'.join(f'{x} {y}' for x in ('Zoé','Álvaro','Bruno','Ana Beatriz','Cecília','Davi','Íris') for y in ('Souza','Almeida Prado','Lima','Costa','Nogueira'))
    g.fill('#nomes',n);g.click('#az');print(g.input_value('#nomes').split('\n')[:8]);g.fill('#sem','8/2, 9/2, 5/7 a 23/7, 31/2');P('ch2');print(g.text_content('#av'))
    for m in range(12):g.select_option('#mes',str(m));print(m+1,g.text_content('#av'),g.eval_on_selector_all('.folha:first-child thead tr:nth-child(2) th','e=>e.map(x=>x.textContent).join(" ")'))
    g.select_option('#mes','t');P('chT');g.fill('#vaz','30');P('ch65')
    g.select_option('#tipo','col');g.fill('#vaz','5');g.fill('#cols','Autorização do passeio\nLivro devolvido\nTrabalho de ciências');P('col')
