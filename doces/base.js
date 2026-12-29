const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// aceita 7,50 / 7.50 / 1.500 / 1.500,00
const pn=v=>{v=String(v).trim().replace(/[^\d.,-]/g,'');if(v.includes(','))v=v.replace(/\./g,'').replace(',','.');else if(/^\d{1,3}(\.\d{3})+$/.test(v))v=v.replace(/\./g,'');const n=parseFloat(v);return isFinite(n)&&n>0?n:0};
const V=i=>pn($(i).value),rs=n=>n.toLocaleString('pt-BR',{style:'currency',currency:'BRL'}).replace(/\u00a0/g,' '),nf=(n,d=0)=>n.toLocaleString('pt-BR',{maximumFractionDigits:d});
const kg=g=>g>=1000?nf(g/1000,2)+' kg':nf(g)+' g';
const linhas=a=>a.filter(Boolean).map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');
const guarda=(k,v)=>{try{localStorage.setItem('doce-'+k,JSON.stringify(v))}catch(e){}},le=k=>{try{return JSON.parse(localStorage.getItem('doce-'+k))}catch(e){return null}};
const zap=t=>window.open('https://wa.me/?text='+encodeURIComponent(t),'_blank','noopener');
// no celular, mostra o resultado numa faixa enquanto a pessoa preenche
document.addEventListener('DOMContentLoaded',()=>{const r=document.querySelector('.res'),big=r&&r.querySelector('.big'),pa=document.querySelector('.pain');if(!r||!window.IntersectionObserver)return;const f=document.createElement('button');f.type='button';f.className='fita';f.hidden=true;document.body.append(f);let vr=0,vp=0;const w=()=>{f.hidden=vr||!vp||!/\d/.test(big.textContent);f.innerHTML=`<span>${esc(r.firstElementChild.textContent)}</span><b>${esc(big.textContent)}</b>`};new IntersectionObserver(e=>{e.forEach(x=>{if(x.target===r)vr=x.isIntersecting;else vp=x.isIntersecting});w()}).observe(r);new IntersectionObserver(e=>{vp=e[0].isIntersecting;w()}).observe(pa);new MutationObserver(w).observe(big,{childList:true,characterData:true,subtree:true});f.onclick=()=>r.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});
// preço que deixa a margem pedida depois das taxas; null se não fecha
const preco=(c,m,t)=>m+t<100?c/(1-(m+t)/100):null;
