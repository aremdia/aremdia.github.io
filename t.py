import http.server,threading,functools,os,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(H,directory='/home/claude/folhamimeo'));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8125/professores/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in ['','caca-palavras','nome-pontilhado','nota-por-acertos','tabuada','bingo','calendario-2027']:
        for w,s in((390,'light'),(390,'dark'),(1200,'light')):
            g=b.new_page(viewport={'width':w,'height':900},color_scheme=s);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(B+k);g.wait_for_timeout(500)
            ov=g.evaluate('document.documentElement.scrollWidth-innerWidth')
            if er or ov>0:print('!!',k,w,s,er,ov)
            g.screenshot(path=f'/tmp/m_{k or "home"}_{w}{s}.png',full_page=True)
            if w==1200:
                print(k or 'home',len(g.title()),len(g.get_attribute('meta[name=description]','content')))
                if k:g.pdf(path=f'/tmp/m_{k}.pdf',prefer_css_page_size=True)
    g=b.new_page(viewport={'width':360,'height':800});rq=[];g.on('request',lambda r:rq.append(r.url));g.goto(B);g.screenshot(path='/tmp/m360.png');g.fill('#nome','Íris & Zoé');g.click('#fn button');g.wait_for_timeout(500);print(g.input_value('#nomes'),'| enviado ao servidor?',any('ris' in u.split('#')[0] for u in rq))
    # stress caça-palavras
    g=b.new_page(viewport={'width':1200,'height':900});g.goto(B+'caca-palavras')
    r=g.evaluate('''()=>{const F=[];for(const nv of[1,2,3])for(const t of Object.keys(TEMAS))for(let i=0;i<15;i++){$('nivel').value=nv;$('pal').value=TEMAS[t].split(',').join('\\n');novo();if(!R){F.push('nulo');continue}
      for(const p of R.pos){const dy=Math.sign(p.fy-p.y),dx=Math.sign(p.fx-p.x);let s='';for(let k=0;k<p.w.k.length;k++)s+=R.g[p.y+dy*k][p.x+dx*k];if(s!==p.w.k)F.push(s+'!='+p.w.k);const o=acha(R.g,p.w.k).length;if(o!==1&&!(o===2&&[...p.w.k].reverse().join('')===p.w.k))F.push(p.w.k+' x'+o);if(nv==1&&dy&&dx)F.push('diag');if(nv<3&&(dx<0||(dy<0&&!dx)))F.push('inv')}
      if(R.pos.length!==R.ws.length)F.push('falta');const dentro=R.ws.map(w=>w.k+' '+[...w.k].reverse().join('')).join(' ');const ruins=FEIAS.filter(k=>acha(R.g,k).length&&!dentro.includes(k));if(ruins.length)F.push('feia '+ruins+' '+t)}return F}''');print('caça 225 grades, falhas:',r[:10])
    for v in ['inconstitucionalmente\npé-de-moleque\n\noi','\n'.join('palavra'+'abcdefghij'[i%10]*(i//10+1) for i in range(45)),'']:
        g.fill('#pal',v);g.wait_for_timeout(800);print(repr(g.text_content('#av')),g.evaluate('N'))
    g.goto(B+'nome-pontilhado');g.wait_for_timeout(300)
    for t in ['pontos','bastao','cursiva']:
        g.select_option('#tipo',t);g.fill('#nomes','Ana\nMaria Eduarda Gonçalves\nJoão Guilherme');g.wait_for_timeout(200);g.pdf(path=f'/tmp/n_{t}.pdf',prefer_css_page_size=True)
    g.goto(B+'nota-por-acertos')
    for q,v,m,c in((20,10,6,1),(3,10,6,1),(30,10,7,1),(100,100,60,0),(7,2.5,1.5,2)):
        g.fill('#qt',str(q));g.fill('#val',str(v));g.fill('#min',str(m));g.select_option('#cas',str(c));print(g.text_content('#res'));g.pdf(path=f'/tmp/q_{q}.pdf',prefer_css_page_size=True)

    g.on('pageerror',lambda e:print('ERRO',e))
    g.goto(B+'tabuada')
    P=lambda n:g.pdf(path=f'/tmp/x_{n}.pdf',prefer_css_page_size=True)
    for tp in 'cbm':
        for sel in ([1,2,3,4,5,6,7,8,9,10],[7],[2,5,10],[2,3,4,5],[1,2,3,4,5,6],[2,3,4,5,6,7,8]):
            g.evaluate('([a,t])=>{S=new Set(a);$("tipo").value=t;sorte()}',[sel,tp]);P(f'tab_{tp}{len(sel)}')
    for q in('20','40','60'):
        g.evaluate('q=>{S=new Set([10,9,8]);$("qtd").value=q;sorte()}',q);P('mix'+q)
    print('contas no gabarito:',g.locator('.folha:last-child .pg [style*="flex-end"]').count());print('contas erradas:',g.evaluate("""()=>{let e=0;document.querySelectorAll('.folha:last-child .pg [style*="flex-end"]').forEach(d=>{const m=d.textContent.match(/(\\d+) × (\\d+) =\\s*(\\d+)/);if(!m||m[1]*m[2]!=m[3])e++});return e}"""))
    g.goto(B+'bingo')
    for tm in ['Alfabeto','Sílabas','Números','Animais']:
        for tam in '345':
            g.evaluate('([a,b])=>{$("tam").value=b;usa(a)}',[tm,tam]);print(tm,tam,g.evaluate('[C.length,new Set(C.map(c=>[...c].sort().join())).size,C.every(c=>new Set(c).size===c.length)]'),g.text_content('#av'));
            if g.evaluate('C.length'):P(f'bin_{tm[:3]}{tam}')
    g.goto(B+'calendario-2027');P('cal_ano');g.fill('#datas','04/02 Início das aulas\n12/06/2027 - Festa junina\n31/02 Nada\n15/10 Dia dos Professores');print(g.text_content('#av'));P('cal_ano2');print(g.eval_on_selector_all('#lista li','e=>e.map(x=>x.textContent)'));g.select_option('#que','meses');P('cal_mes')
