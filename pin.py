# imagens do Pinterest + listas (RSS) que ele lê sozinho. Pin novo = entrada em PINS (no fim da lista) e rodar.
import re,json,html,os
from datetime import datetime,timedelta,timezone
from playwright.sync_api import sync_playwright
F='/home/claude/folhamimeo/';D='https://folhamimeo.nortedigital-negocios.workers.dev/'
src=open('/home/claude/fontes/d.py').read();g={}
for n in('BAL','BAT','TER','FOR','FRN'):
    m=re.search(rf"^{n}='(<svg.*?</svg>)'",src,re.M|re.S);g[n]=m.group(1)
C=lambda n:f'file:///home/claude/fontes/cap/{n}.png'
fo=lambda n,l,t,w,r=0:f'<img class="fo" src="{C(n)}" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({r}deg)">'
def esc(bg,ink,tit,sub,corpo,s=104):return f'<body class="e" style="background:{bg};color:{ink}"><h1 style="font-size:{s}px">{tit}</h1><p>{sub}</p>{corpo}'
def tab(cab,ls,fs):return f'<table style="font-size:{fs}px"><tr>'+''.join(f'<th>{c}</th>' for c in cab)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in l)+'</tr>' for l in ls)+'</table>'
def doc(bg,ink,tit,sub,corpo,s=108,cls='d'):return f'<body class="{cls}" style="background:{bg};color:{ink}"><h1 style="font-size:{s}px">{tit}</h1><p>{sub}</p>{corpo}'
et=lambda n,l,t,r:f'<img class="et" src="{C("et_"+n)}" style="left:{l}px;top:{t}px;width:570px;transform:rotate({r}deg)">'
P='professores/';O='doces/'
# (arquivo, lista, link, título até 100, descrição, desenho)
PINS=[
('etiquetas-escolares','escola',P+'etiquetas-escolares','Etiquetas escolares com nome para imprimir grátis','Digite o nome da criança, escolha o desenho e a cor e imprima. Uma folha A4 traz etiquetas para caderno, livro e lápis. Dá para usar papel adesivo ou papel comum com cola. Sem cadastro.',
 esc('#ffd84d','#2a1d63','Etiquetas escolares com nome','Digite, imprima e recorte. Grátis.',fo('kit',90,535,820,-3))),
('calendario-2027','escola',P+'calendario-2027','Calendário 2027 para imprimir com feriados nacionais','O ano inteiro em uma folha A4, com os feriados nacionais marcados. Também dá para imprimir um mês por folha e acrescentar as datas da sua escola. Grátis e sem cadastro.',
 esc('#43308f','#fff','Calendário 2027 para imprimir','Com os feriados nacionais. Grátis.',fo('cal',120,440,760),100)),
('xicaras-em-gramas','doces',O+'xicaras-em-gramas','Tabela de xícaras em gramas para bolos e doces','Quanto pesa uma xícara de farinha, açúcar, chocolate em pó, manteiga e mais. Medida rasa, xícara de 240 ml, pesos aproximados. No link, a tabela completa e o conversor de gramas para xícaras.',
 doc('#b3124f','#fff','Xícaras em gramas','Xícara de 240 ml, medida rasa',tab(['Ingrediente','1 xícara','1/2 xícara'],[['Farinha de trigo','120 g','60 g'],['Açúcar','200 g','100 g'],['Açúcar mascavo','215 g','107 g'],['Chocolate em pó','90 g','45 g'],['Cacau em pó','100 g','50 g'],['Amido de milho','130 g','65 g'],['Leite em pó','120 g','60 g'],['Leite condensado','300 g','150 g'],['Manteiga','225 g','112 g'],['Óleo','220 g','110 g']],43),122)),
('etiquetas-turma','escola',P+'etiquetas-escolares','Etiquetas com nome para a turma toda: cole a lista e imprima','Para professoras e professores: cole os nomes da turma e saem as etiquetas de todas as crianças na mesma folha, 12 por página. Boas para caderno, cabide e gaveta. Oito desenhos e seis cores. Grátis.',
 esc('#43308f','#fff','Etiquetas para a turma toda','Cole a lista de nomes e imprima. Grátis.',et('Helena',60,425,-3)+et('Miguel',360,690,3)+et('Alice',60,945,-2)+et('Théo',360,1205,3),106)),
('lista-de-chamada-2027','escola',P+'lista-de-chamada','Lista de chamada 2027 para imprimir, com os dias do mês','Cole os nomes da turma e escolha o mês. A lista sai pronta em A4, sem fins de semana e feriados nacionais de 2027. Também faz folha de controle de entregas. Grátis e sem cadastro.',
 esc('#bfe8dc','#17443b','Lista de chamada 2027','Já com os dias de aula de cada mês. Grátis.',fo('chamada',90,430,820,2),112)),
('ovos-de-pascoa','doces',O+'ovos-de-pascoa','Quanto chocolate vai em cada ovo de Páscoa: tabela por forma','O número da forma não é o peso da casca. Veja quanto chocolate vai na forma de 250 g, 350 g e 500 g. No link, a calculadora faz a lista de compras e o preço de cada ovo da sua encomenda. Grátis.',
 doc('#ffd0e0','#3a1220','Quanto chocolate vai em cada ovo?','Peso médio de uma casca, sem recheio','<div class="art" style="margin:26px 0 30px">'+g['FOR']+'</div>'+tab(['Forma','Uma casca','Com 1 kg faz'],[['250 g','90 a 100 g','10 a 11 cascas'],['350 g','125 a 145 g','6 a 8 cascas'],['500 g','165 a 230 g','4 a 6 cascas']],44),104)),
('caca-palavras','escola',P+'caca-palavras','Caça-palavras para imprimir: faça com as suas palavras','Escreva as palavras da aula, escolha entre três níveis de dificuldade e imprima em A4. O gabarito sai em outra folha. Tem temas prontos: animais, frutas, corpo humano, folclore. Grátis.',
 esc('#ff8a66','#2a1d63','Caça-palavras com as suas palavras','Sai com gabarito. Grátis.',fo('caca2',340,640,630,6)+fo('caca',60,525,720,-3),100)),
('nome-pontilhado','escola',P+'nome-pontilhado','Nome pontilhado para imprimir: treino de escrita com o nome','Digite o nome da criança e imprima a folha para cobrir, em letra bastão pontilhada ou cursiva. Cole a lista da turma e sai uma folha para cada criança. Grátis e sem cadastro.',
 esc('#a9d8f5','#2a1d63','Nome pontilhado para cobrir','Em letra bastão ou cursiva. Grátis.',fo('nomec',330,560,640,5)+fo('nome',50,430,740,-3),106)),
('docinhos-por-lata','doces',O+'docinhos-por-lata','Quantos brigadeiros rende uma lata de leite condensado?','Rendimento de uma lata de 395 g para cada tamanho de docinho, do mini ao de vender na unidade. No link, a calculadora diz quantas latas comprar para a sua encomenda.',
 doc('#c9f0dc','#3a1220','Quantos docinhos rende uma lata?','Lata de 395 g, cerca de 440 g de massa pronta','<div class="art" style="margin:22px 0 24px">'+g['BAL']+'</div>'+tab(['Cada um','Uma lata rende','Para 100'],[['10 g','44 docinhos','3 latas'],['12 g','36 docinhos','3 latas'],['15 g','29 docinhos','4 latas'],['20 g','22 docinhos','5 latas'],['25 g','17 docinhos','6 latas']],42),100)),
('bingo-de-letras','escola',P+'bingo','Bingo de letras para imprimir, com cartelas diferentes','Cartelas de letras, sílabas, números ou das palavras que você escrever. Cada criança recebe uma cartela diferente, e as fichas para sortear saem junto. Grátis, em folha A4.',
 esc('#ffb3c7','#2a1d63','Bingo de letras','Cartelas diferentes para a turma. Grátis.',fo('bingo',90,440,820,-2),130)),
('festa-por-pessoa','doces',O+'festa','Quantidade de bolo, docinhos e salgados por pessoa para festa','Tabela por número de adultos: 100 g de bolo, 5 docinhos e 10 salgados para cada um. No link, a calculadora separa adultos e crianças e já faz o orçamento. Grátis.',
 doc('#3a1220','#ffeef4','Quanto fazer para a festa?','Conta para adultos, sem almoço ou jantar',tab(['Pessoas','Bolo','Docinhos','Salgados'],[[str(n),f'{n//10} kg',str(n*5),f'{n*10:,}'.replace(',','.')] for n in(10,20,30,40,50,60,80,100)],50),112)),
('btus-para-quarto','casa','ar/quantos-btus-quarto','Quantos BTUs para o quarto? Tabela por metro quadrado','Tabela para quarto com duas pessoas e uma TV, com e sem sol forte. No link, a calculadora ajusta para o seu cômodo. É a regra prática dos fabricantes: teto de zinco e último andar pedem mais.',
 doc('#ffb057','#24182b','Quantos BTUs para o quarto?','Para duas pessoas e uma TV',tab(['Tamanho','Sem sol forte','Com sol forte'],[['9 m²','9.000','9.000'],['10 m²','9.000','12.000'],['12 m²','9.000','12.000'],['15 m²','12.000','18.000'],['16 m²','12.000','18.000'],['18 m²','12.000','18.000'],['20 m²','18.000','18.000'],['25 m²','18.000','24.000']],52),112,'a')),
]
exec(open('/home/claude/fontes/lote2.py').read())
# lote2.ok guarda quantas do lote 2 já saíram: 4 em 05/01/2027, 8 em 12/01/2027
N2=int(open('/home/claude/fontes/lote2.ok').read()) if os.path.exists('/home/claude/fontes/lote2.ok') else 0
PINS+=L2[:N2]
QD={x[0]:datetime(2027,1,5 if i<4 else 12,12,i,tzinfo=timezone.utc) for i,x in enumerate(L2)}
CSS=f'''<style>@font-face{{font-family:An;src:url(file://{F}professores/f/andika-latin-700-normal.woff2);font-weight:700}}@font-face{{font-family:An;src:url(file://{F}professores/f/andika-latin-400-normal.woff2);font-weight:400}}@font-face{{font-family:Sh;src:url(file://{F}doces/f/shrikhand.woff2)}}@font-face{{font-family:Fi;src:url(file://{F}doces/f/figtree.woff2);font-weight:300 900}}@font-face{{font-family:Ou;src:url(file://{F}f/outfit.woff2);font-weight:100 900}}
*{{box-sizing:border-box}}body{{margin:0;width:1000px;height:1500px;overflow:hidden;position:relative;padding:64px 64px 0}}h1{{margin:0;line-height:1.05;text-wrap:balance}}p{{margin:18px 0 0;font-size:40px;line-height:1.25}}.e{{font-family:An}}.e h1{{letter-spacing:-.015em}}.a{{font-family:Ou}}.a h1{{font-weight:800;letter-spacing:-.02em}}.d{{font-family:Fi}}.d h1{{font-family:Sh;font-weight:400;line-height:1.1}}
.fo{{position:absolute;box-shadow:0 14px 34px #0004}}.et{{position:absolute;border-radius:16px;box-shadow:0 10px 26px #0005}}.art svg{{display:block;width:100%;height:auto}}.art{{width:760px}}table{{width:100%;border-collapse:collapse;margin-top:34px;font-weight:600;font-variant-numeric:tabular-nums}}th{{font-size:.76em;font-weight:500;text-align:left;padding:0 0 12px}}td{{border-top:3px solid color-mix(in srgb,currentColor 35%,transparent);padding:.44em 0}}td+td,th+th{{text-align:right}}</style>'''
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1000,'height':1500})
        for a,l,u,t,d,h in PINS:
            assert len(t)<=100 and len(d)<=500,(a,len(t),len(d));assert os.path.exists(F+(u+'.html')),u
            open('/tmp/pin.html','w').write('<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8">'+CSS+h);pg.goto('file:///tmp/pin.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(250)
            r=pg.evaluate('''()=>{const t=document.querySelector('table'),f=[...document.querySelectorAll('.fo,.et')],p=document.querySelector('p').getBoundingClientRect().bottom;return[t?Math.round(t.getBoundingClientRect().bottom):0,Math.round(p),f.length?Math.round(Math.min(...f.map(x=>x.getBoundingClientRect().top))):0,document.fonts.size]}''');print(a,r)
            pg.screenshot(path=F+f'pin/{a}.jpg',type='jpeg',quality=88)
        pg.set_viewport_size({'width':800,'height':800});pg.set_content('<body style="margin:0;background:#1d2230"><svg viewBox="0 0 64 64" width="800" height="800"><g transform="translate(6.5 5.5) scale(.8)"><path d="M32 8l14 42-14-9-14 9z" fill="#ffb057"/><path d="M32 8l14 42-14-9z" fill="#ff6f9f"/></g></svg>');pg.screenshot(path=F+'pin/perfil.png')
    base=datetime(2026,12,29,12,0,tzinfo=timezone.utc);N={'escola':'Folhas e atividades para imprimir','doces':'Tabelas para quem faz doces','casa':'Contas da casa'}
    for l,n in N.items():
        it=''.join(f'<item><title>{html.escape(t)}</title><link>{D}{u}</link><guid isPermaLink="false">pin-{a}</guid><description>{html.escape(d)}</description><enclosure url="{D}pin/{a}.jpg" length="{os.path.getsize(F+f"pin/{a}.jpg")}" type="image/jpeg"/><media:content url="{D}pin/{a}.jpg" medium="image"/><pubDate>{(QD.get(a) or base+timedelta(minutes=i)).strftime("%a, %d %b %Y %H:%M:%S +0000")}</pubDate></item>' for i,(a,ll,u,t,d,h) in enumerate(PINS) if ll==l)
        open(F+f'pin/{l}.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>{n}</title><link>{D}</link><description>{n}. Ferramentas grátis da Norte Digital.</description><language>pt-br</language>{it}</channel></rss>')
