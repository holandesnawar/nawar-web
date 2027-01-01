const {chromium}=require('playwright'),fs=require('fs');const F='../frames/',L='/home/user/nawar-web/video/ugc-nawar-5/assets/img/';
const row=(k,v,p,c='')=>`<div class="row ${c}">${k!==null?`<span class=k>${k}</span>`:''}<span class=v>${v}</span><i style="--p:${p}"></i></div>`;
const cap=t=>`<div class=cap>${t}</div>`;
const shot=(img,body,o={})=>`<img class=bg src="${img}" style="${o.bg||''}">${o.g===0?'':`<div class=grade style="--go:${o.g||.46}"></div>`}${body}`;
const arrow='<svg viewBox="3 3 18 18" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M6 13l6 6 6-6"/></svg>';
const top=(y,h,st='')=>`<div class=top style="--t:${y}px;${st}">${h}</div>`;
const S={
'1_hook1':shot(F+'v1_hook.png',top(156,'<div class=h>Hablas español.<br><b>Vives en Holanda.</b></div>')+cap('no te sientes <b>EN CASA</b>')),
'2_lista':shot(F+'v2_lista.png',top(142,row(null,'Estabilidad','0','off')+row(null,'Un futuro mejor','0','off')+row(null,'Para toda tu familia','62%','on'),'--rh:104px')+cap('y toda tu familia.'),{bg:'transform:scale(1.04);transform-origin:0 0'}),
'3_colegio':shot('src/colegio.png',top(150,row('Ellos','Haal jij de kinderen op?','100%','on')+row('Tú','Ja… ja…','0','off'))+cap('y tú <b>SOLO ASIENTES.</b>')),
'4_trabajo':shot('src/trabajo.png',top(150,row('Piensas','Tengo una idea.','100%','on')+row('Dices','Nada.','0','off'))+cap('cosas por decir,'),{g:.25}),
'5_anos':shot(F+'v2_anos.png',top(156,'<div class=h>Tu neerlandés<br><b>sigue igual.</b></div>')+cap('con los <b>AÑOS,</b>')),
'6_ingles':`<style>.cap{text-shadow:none}.a{position:absolute;left:72px}.kk{font:600 40px/1 Inter;letter-spacing:-.01em;color:rgba(255,255,255,.8)}.nl{margin-left:-4px;font:600 80px/1 Poppins;letter-spacing:-.035em}.big{margin-left:-10px;font:600 180px/.96 Poppins;letter-spacing:-.05em;color:var(--sky)}.rule{width:936px;height:2px;background:rgba(255,255,255,.25)}.rule i{position:absolute;left:0;top:-1px;height:4px;background:var(--sky)}</style>
 <img class=a src="${L}logo-principal-blanco.png" style="top:156px;height:96px">
 <div class="a kk" style="top:332px">Tú</div><div class="a nl" style="top:390px">Ik wil graag een…</div><div class="a rule" style="top:502px"><i style="width:643px"></i></div>
 <div class="a kk" style="top:566px">Ellos</div><div class="a big" style="top:626px">Shall we<br>speak<br>English?</div><div class="a rule" style="top:1192px"><i style="width:936px"></i></div>`+cap('al <b>INGLÉS,</b>'),
'7_final':shot(F+'final.png',top(154,'<div class=q>Haal jij de kinderen op?</div>')+top(220,'<div class=h>Ja, ik haal ze op.</div>')+top(362,'<div class=row style="--rh:0px"><i style="--p:100%"></i></div>')+cap('en <b>NEERLANDÉS.</b>')),
'8_cta':shot(F+'cta.png',cap('en el botón')+`<div class=btn>Haz clic en el botón ${arrow}</div>`,{g:0}),
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in S){fs.writeFileSync(__dirname+`/${k}.html`,`<!doctype html><meta charset=utf8><link rel=stylesheet href=kit.css><body>${S[k]}`);
await p.goto('file://'+__dirname+`/${k}.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
const o=await p.evaluate(()=>[...document.querySelectorAll('.v,.h,.nl,.big,.cap')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.left),Math.round(q.right),Math.round(q.top),Math.round(q.bottom)].join()}).join(' | '));console.log(k,o);
await p.screenshot({path:__dirname+`/${k}.png`})}
await p.setViewportSize({width:2160,height:1920});fs.writeFileSync(__dirname+'/board.html','<body style="margin:0;display:flex;flex-wrap:wrap">'+Object.keys(S).map(k=>`<img src=${k}.png width=540 height=960>`).join(''));
await p.goto('file://'+__dirname+'/board.html');await p.waitForTimeout(500);await p.screenshot({path:__dirname+'/board.png'});await b.close()})()
