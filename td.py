import http.server,threading,functools,os,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8126),functools.partial(H,directory='/home/claude/folhamimeo'));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8126/doces/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in ['','ovos-de-pascoa','quanto-cobrar-ovo-de-colher','materiais-ovos-de-pascoa','festa','docinhos-por-lata','converter-forma','xicaras-em-gramas']:
        for w,s in((360,'light'),(390,'dark'),(1200,'light')):
            g=b.new_page(viewport={'width':w,'height':850},color_scheme=s);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('requestfailed',lambda r:er.append(r.url));g.goto(B+k);g.wait_for_timeout(300)
            ov=g.evaluate('document.documentElement.scrollWidth-innerWidth')
            if er or ov>0:print('!!',k,w,er,ov)
            g.screenshot(path=f'/tmp/d_{k or "home"}_{w}{s}.png',full_page=True)
            if w==1200:
                print(k or 'home',len(g.title()),len(g.get_attribute('meta[name=description]','content')),'|',g.text_content('.big'),'|',g.eval_on_selector_all('.res dl div','e=>e.map(x=>x.innerText.replace(/\\n/g,": "))'))
                for h in g.eval_on_selector_all('a[href]','e=>e.map(x=>x.href)'):
                    if '127.0.0.1' in h:
                        r=g.request.get(h)
                        if r.status!=200:print('link',h,r.status)
    g=b.new_page();g.on('pageerror',lambda e:print('ERRO',e));g.goto(B)
    # conferência independente do preço
    def f(i,v):g.fill('#'+i,v)
    c=7+16/200*40+13/200*20+9/130*80+30*.10+2+15; import math
    print('brigadeiro esperado',math.ceil(c/.7/30*100)/100)
    f('tax','5');f('hoje','1,50');print(g.text_content('.big'),'esperado',math.ceil(c/.65/30*100-1e-6)/100,g.inner_text('#det').replace('\n',' '))
    f('mar','96');print(g.text_content('#av'));f('mar','30');f('rend','');print(g.text_content('#av'))
    g.click('#ex >> text=Bolo no pote');print(g.text_content('.big'));g.click('#mais');g.fill('.ing:last-child [data-c="0"]','Morango');g.fill('.ing:last-child [data-c="1"]','1.500,50');g.fill('.ing:last-child [data-c="2"]','1.000');g.fill('.ing:last-child [data-c="3"]','100');print(g.text_content('.big'));g.reload();print('guardou',g.text_content('.big'),g.locator('.ing').count());g.click('.ing:last-child .x');print(g.text_content('.big'))
    g.goto(B+'ovos-de-pascoa');ch=(10*98+5*140)*1.1;print('ovos',g.text_content('#kg'),ch);g.click('#tipo [data-t="2"]');print(g.text_content('#kg'),g.input_value('#r250'),g.inner_text('#pre').replace('\n',' '))
    for q in ['q250','q350','q500']:g.fill('#'+q,'0')
    print(g.text_content('#av'))
    g.goto(B+'converter-forma');g.fill('#rec','3 ovos\n1/2 xícara de óleo\n½ colher de sal\n1 1/2 xícara de açúcar\n1.500 g de farinha\nsal a gosto\n200ml de leite\n<b>x');print(g.inner_text('#det'))
    for t in 'qtf':g.select_option('#pt',t);print(t,g.text_content('#f'))
    g.fill('#pb','30');print(g.text_content('#av'))
    g.goto(B+'xicaras-em-gramas');g.fill('#g','300');print(g.text_content('#t'),g.text_content('#r'))
    g.goto(B+'festa');g.fill('#ad','25');g.fill('#cr','25');g.fill('#pb','90');print(g.inner_text('.res').replace('\n',' '))
    with g.expect_popup() as pp:g.click('#zap')
    print(pp.value.url[:200])
    g=b.new_page();g.on('pageerror',lambda e:print('ERRO',e));g.goto(B+'quanto-cobrar-ovo-de-colher')
    for k in('250','350','500'):
        for c in('50','70','90'):g.select_option('#k',k);g.fill('#pc',c);print(k,c,g.text_content('#p'),end=' | ')
    print(g.inner_text('table').replace('\n',' '));g.fill('#tax','12');print(g.inner_text('.res').replace('\n',' '))
    g.goto(B+'materiais-ovos-de-pascoa');print(g.inner_text('.res').replace('\n',' '));g.fill('[data-p="0"]','25');g.fill('[data-p="1"]','70');g.check('[data-j="7"]');print(g.inner_text('#det').replace('\n',' '));g.select_option('#t','2');print(g.text_content('#f'),g.inner_text('#lis').replace('\n',' ')[:260]);g.reload();print('guardou',g.input_value('#t'),g.is_checked('[data-j="7"]'),g.input_value('[data-p="1"]'));g.fill('#d','0');print(g.text_content('#av'))
    b.close()
