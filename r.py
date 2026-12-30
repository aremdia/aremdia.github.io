# página inicial, sitemap, robots, redirecionamentos e configuração do endereço único
import glob,os,json
F='/home/claude/folhamimeo/';D='https://folhamimeo.nortedigital-negocios.workers.dev/';HOJE='2026-12-29'
S=[('ar','Frio na Medida','Ar-condicionado','Descubra o tamanho certo do aparelho e quanto ele gasta na conta de luz.',[('','Calcular os BTUs'),('quanto-gasta-ar-condicionado','Quanto gasta por mês'),('quantos-btus-quarto','Tabela para quartos'),('pmoc','PMOC: quem precisa')]),
('professores','Folha Mimeo','Para professores','Monte folhas de atividade em minutos e imprima para a turma toda.',[('etiquetas-escolares','Etiquetas escolares com nome'),('lista-de-chamada','Lista de chamada 2027'),('caca-palavras','Caça-palavras'),('nome-pontilhado','Nome pontilhado')]),
('doces','Conta de Doceira','Para quem vende doces','Saiba quanto comprar, quanto cobrar e quanto sobra em cada encomenda.',[('','Preço de doces e bolos'),('ovos-de-pascoa','Ovos de Páscoa'),('quanto-cobrar-ovo-de-colher','Quanto cobrar no ovo de colher'),('festa','Quantidades para festa')])]
T='Ferramentas grátis para casa, escola e doces | Norte Digital';X='Calculadoras e geradores grátis, sem cadastro: BTU de ar-condicionado, atividades para imprimir, preço de doces e ovos de Páscoa.'
ld=json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Norte Digital","url":D,"inLanguage":"pt-BR"},ensure_ascii=False)
open(F+'index.html','w').write(f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{X}">
<meta name="p:domain_verify" content="c39a9e71dc00785e3acc29b0d8f4d383"/><meta name="google-site-verification" content="tDr79EjJla55YCZ_66ZqRZB62MYRXXGhdkYu6-1258E"><link rel="canonical" href="{D}"><link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{T}"><meta property="og:description" content="{X}"><meta property="og:type" content="website"><meta property="og:url" content="{D}"><meta property="og:locale" content="pt_BR"><script type="application/ld+json">{ld}</script>
<style>@font-face{{font-family:Outfit;src:url(f/outfit.woff2);font-weight:100 900;font-display:swap}}@font-face{{font-family:Shrikhand;src:url(doces/f/shrikhand.woff2);font-display:swap}}@font-face{{font-family:Cursiva;src:url(professores/f/playwrite-br-latin-400-normal.woff2);font-display:swap}}
:root{{color-scheme:light dark}}*{{box-sizing:border-box;min-width:0}}body{{margin:0;font:17px/1.5 Outfit,system-ui,sans-serif;background:light-dark(#fff,#15171c);color:light-dark(#1d2230,#f2f3f7)}}.in{{max-width:1120px;margin:auto}}header,footer{{padding:clamp(28px,5vw,60px) max(5vw,18px)}}header b{{font-weight:600}}h1{{font-size:clamp(33px,5.6vw,62px);line-height:1.06;letter-spacing:-.02em;font-weight:700;margin:14px 0 0;max-width:17ch;text-wrap:balance}}p{{margin:.6em 0 0;max-width:52ch}}
section{{padding:clamp(30px,4.6vw,58px) max(5vw,18px)}}section .in{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:22px 48px;align-items:start}}h2{{margin:2px 0 0;font-size:clamp(31px,4.4vw,48px);line-height:1.2;font-weight:700}}h2 a{{text-decoration:none}}.ar{{background:#ffb057;color:#24182b}}.professores{{background:#43308f;color:#fff}}.doces{{background:#b3124f;color:#fff}}.professores h2{{font:400 clamp(28px,3.9vw,42px)/1.6 Cursiva,cursive}}.doces h2{{font:400 clamp(32px,4.5vw,50px)/1.2 Shrikhand,serif}}
ul{{list-style:none;margin:0;padding:0}}li{{border-bottom:1.5px solid currentColor}}li a{{display:flex;justify-content:space-between;gap:12px;padding:13px 0;font-weight:600;font-size:18px;text-decoration:none}}li a::after{{content:"→"}}a{{color:inherit}}a:hover{{text-decoration:underline}}:focus-visible{{outline:3px solid currentColor;outline-offset:3px}}small{{font-size:14px}}</style></head><body>
<header><div class="in"><b>Norte Digital</b><h1>Ferramentas grátis que fazem a conta por você</h1><p>Abra, use e pronto. Sem cadastro.</p></div></header><main>
{"".join(f'<section class="{k}"><div class="in"><div><span>{g}</span><h2><a href="{k}/">{n}</a></h2><p>{d}</p></div><ul>{"".join(f"""<li><a href="{k}/{u}">{t}</a></li>""" for u,t in l)}</ul></div></section>' for k,n,g,d,l in S)}
</main><footer><div class="in"><small>Alguns links dos sites são publicidade e geram comissão. Feito com apoio de inteligência artificial.</small></div></footer></body></html>''')
open(F+'404.html','w').write('<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>Página não encontrada | Norte Digital</title><style>:root{color-scheme:light dark}body{margin:0;padding:12vh 6vw;font:18px/1.5 Arial,sans-serif}a{color:inherit;font-weight:700}</style><h1>Esta página não existe</h1><p>O endereço pode ter mudado.</p><p><a href="/">Ver todas as ferramentas</a></p></html>')
open(F+'favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d2230"/><path d="M32 8l14 42-14-9-14 9z" fill="#ffb057"/><path d="M32 8l14 42-14-9z" fill="#ff6f9f"/></svg>')
# faixa para passar a página adiante no WhatsApp, logo depois da ferramenta
import re
from urllib.parse import quote
FX={'professores':('Ajudou? Passe para o grupo da escola.','#e4dffa','#2a1d63'),'doces':('Conhece mais alguém que vende doces? Passe adiante.','#c9f0dc','#3a1220'),'ar':('Alguém vai comprar um ar-condicionado? Passe esta conta.','#24182b','#fff')}
for f in sorted(glob.glob(F+'*/*.html')):
    k=os.path.relpath(f,F).split('/')[0];n=os.path.basename(f)[:-5]
    if k not in FX or n in('404','kit'):continue
    x=open(f,encoding='utf-8').read();x=re.sub(r'<aside data-zap.*?</aside>','',x,flags=re.S)
    m=re.search(r'<section class="b mesa(?: imp)?">' if k!='ar' else r'<section class="band(?: top)?"[^>]*>',x);assert m,f
    i=x.index('</section>',m.end())+10;t,bg,ink=FX[k]
    nome=re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',x,re.S).group(1)).strip().rstrip('.')
    if n=='index' and k=='professores':nome='Atividades para imprimir, feitas na hora'
    link='https://wa.me/?text='+quote(nome+(' ' if nome.endswith('?') else '. ')+'Grátis e sem cadastro: '+D+k+'/'+('' if n=='index' else n))
    x=x[:i]+f'<aside data-zap class="nao no"><style>@media print{{aside[data-zap]{{display:none}}}}</style><div style="background:{bg};color:{ink};padding:18px max(5vw,18px)"><div style="max-width:1160px;margin:auto;display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center"><b style="font-size:18px">{t}</b><a href="{link}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;min-height:46px;padding:6px 20px;border-radius:8px;background:{ink};color:{bg};font-weight:700;text-decoration:none">Enviar no WhatsApp</a></div></div></aside>'+x[i:]
    open(f,'w',encoding='utf-8').write(x)
# imagem de compartilhamento (Pinterest, WhatsApp) em cada página que tem pin
import pin
vist=set()
for a,l,u,t,d,h in pin.PINS:
    if u in vist:continue
    vist.add(u);f=F+u+'.html';x=open(f,encoding='utf-8').read()
    if 'og:image' not in x:
        assert x.count('<meta property="og:title"')==1,u
        open(f,'w',encoding='utf-8').write(x.replace('<meta property="og:title"',f'<meta property="og:image" content="{D}pin/{a}.jpg"><meta property="og:image:width" content="1000"><meta property="og:image:height" content="1500"><meta property="og:title"'))
# contador de visitas (Cloudflare Web Analytics)
Z="<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"09b6daf4aa0f4c50bf4efd3d1ae88441\"}'></script><!-- End Cloudflare Web Analytics -->"
n=0
for f in sorted(glob.glob(F+'**/*.html',recursive=True)):
    if f.endswith('404.html'):continue
    x=open(f,encoding='utf-8').read()
    if 'data-cf-beacon' in x:continue
    assert x.count('</body>')==1,(f,x.count('</body>'))
    open(f,'w',encoding='utf-8').write(x.replace('</body>',Z+'</body>'));n+=1
print(n,'páginas com contador')
ps=[p for p in sorted(os.path.relpath(x,F)[:-5] for x in glob.glob(F+'**/*.html',recursive=True)) if not p.endswith('404')]
us=[p[:-5] if p.endswith('index') else p for p in ps]
open(F+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{D}{u}</loc><lastmod>{HOJE}</lastmod></url>' for u in us)+'</urlset>\n')
open(F+'robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {D}sitemap.xml\n')
OLD=['caca-palavras','nome-pontilhado','nota-por-acertos','tabuada','bingo','calendario-2027']
open(F+'_redirects','w').write(''.join(f'/{o} /professores/{o} 301\n' for o in OLD)+'/frionamedida /ar/ 301\n/frionamedida/* /ar/:splat 301\n/folhamimeo /professores/ 301\n')
open(F+'wrangler.jsonc','w').write('{\n  "name": "folhamimeo",\n  "compatibility_date": "2026-12-01",\n  "workers_dev": true,\n  "assets": { "directory": "./", "html_handling": "auto-trailing-slash", "not_found_handling": "404-page" }\n}\n')
open(F+'.assetsignore','w').write('.git\n.git/**\n.gitignore\n.assetsignore\nwrangler.jsonc\nREADME.md\nnode_modules\n.wrangler\n')
open(F+'.gitignore','w').write('.wrangler\nnode_modules\n');open(F+'README.md','w').write('# Norte Digital\n\nFerramentas gratuitas: ar-condicionado, professores e doces.\n')
print(len(us),'páginas')
