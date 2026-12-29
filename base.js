const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const num=i=>{const e=$(i),v=parseFloat(e.value);return isFinite(v)&&v>=+e.min&&v<=+e.max?v:NaN};
const cab=nome=>`<div class="cab"><span>Escola: ${esc($('escola')?.value||'')}</span><span>Turma: ${esc($('turma')?.value||'')}</span><span>Nome: ${esc(nome||'')}</span><span>Data: &nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;/</span></div>`;
const roxa=()=>$('tinta')?.value==='roxa'?' roxa':'';
// Mede o texto e desenha uma linha de treino em SVG, com pauta
const LETRA={pontos:{f:'Pontos',c:'currentColor',up:1},bastao:{f:'Andika',c:'#b4b4b4',up:1},cursiva:{f:'Cursiva',c:'#b4b4b4',up:0,w:300}};
const cx=document.createElement('canvas').getContext('2d');
function med(t,l){cx.font=`${l.w||400} 100px ${l.f}`;const m=cx.measureText(t);return{w:Math.max(m.width,m.actualBoundingBoxRight+Math.max(0,m.actualBoundingBoxLeft)),a:m.actualBoundingBoxAscent,d:m.actualBoundingBoxDescent}}
function linha(txt,tipo,max=150,vazia=0){const l=LETRA[tipo],t=l.up?txt.toLocaleUpperCase('pt-BR'):txt,m=med(t,l),H=med('H',l).a,x=med('x',l).a,s=Math.min(max,960/m.w*100),k=s/100,top=Math.max(m.a,H)*k+10,bot=Math.max(m.d*k,l.up?8:med('g',l).d*k)+10,h=top+bot,y=v=>(top-v*k).toFixed(1);
return `<svg viewBox="0 0 1000 ${h.toFixed(1)}" role="img" aria-label="${esc(t)}" style="display:block;width:100%"><g stroke="#9aa7d8" stroke-width="1.6"><path d="M0 ${y(0)}H1000M0 ${y(H)}H1000"/><path d="M0 ${y(l.up?H/2:x)}H1000" stroke-dasharray="9 9"/></g>${vazia?'':`<text x="16" y="${y(0)}" font-family="${l.f}" font-weight="${l.w||400}" font-size="${s.toFixed(1)}" fill="${l.c}"${tipo==='pontos'?' stroke="currentColor" stroke-width="1.1"':''}>${esc(t)}</text>`}</svg>`}
const fontes=()=>Promise.all(['100px Pontos','300 100px Cursiva','400 100px Andika','700 100px Andika'].map(f=>document.fonts.load(f,'Áça')));
