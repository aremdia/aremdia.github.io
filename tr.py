import http.server,threading,functools,os,re
from urllib.parse import urldefrag
from playwright.sync_api import sync_playwright
R='/home/claude/folhamimeo'
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q if os.path.exists(q) else q+'.html'
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8128),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8128/';N='https://folhamimeo.nortedigital-negocios.workers.dev/'
us=[u.replace(N,B) for u in re.findall('<loc>(.*?)</loc>',open(R+'/sitemap.xml').read())]
with sync_playwright() as p:
    b=p.chromium.launch();vis=set();bad=0
    for u in us:
        g=b.new_page(viewport={'width':375,'height':800});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 and '127.0.0.1' in r.url else 0);g.goto(u,wait_until='domcontentloaded');g.wait_for_timeout(250)
        can=g.get_attribute('link[rel=canonical]','href')
        if can.replace(N,B)!=u:er.append('canonical '+can)
        if g.evaluate('document.documentElement.scrollWidth-innerWidth')>0:er.append('largura')
        for h in g.eval_on_selector_all('a[href]','e=>e.map(x=>x.href)'):
            h=urldefrag(h)[0]
            if h.startswith(B) and h not in vis:
                vis.add(h);s=g.request.get(h).status
                if s!=200:er.append(f'link {h} {s}')
        if er:bad+=1;print(u,er)
        g.close()
    print(len(us),'páginas;',len(vis),'links internos; com problema:',bad)
    for w,s in((1200,'light'),(375,'light')):
        g=b.new_page(viewport={'width':w,'height':900},color_scheme=s);g.goto(B);g.wait_for_timeout(400);g.screenshot(path=f'/tmp/r{w}.png',full_page=True)
