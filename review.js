(()=>{
const page=location.pathname.split('/').pop().replace('.html','') || 'index'
const marks=[]
function mark(e,t){
 if(!e||e.hasAttribute('data-review'))return
 e.setAttribute('data-review','已确认 · '+t);e.classList.add('copy-box');marks.push(e)
}
const all=s=>Array.from(document.querySelectorAll(s)), one=s=>document.querySelector(s)
function yellow(e,id){
 if (!e) return
 mark(e,id)
 e.classList.add('copy-yellow')
 e.dataset.review='本次标注 · '+id
}
if(page==='index'){
 yellow(one('h1 .copy-title'),'index-1 / 2')
 yellow(one('.hero-lede'),'index-3')
 all('#services .home-case > p').forEach((e,i)=>yellow(e,'index-'+[4,7,10,13][i]))
 all('#services .home-case dd').forEach((e,i)=>yellow(e,'index-'+[5,6,8,9,14,15][i]))
 yellow(one('.split-quote'),'index-28')
 yellow(one('.split-text'),'index-29')
 yellow(one('#about .about-copy'),'index-30')
 all('.commit-list li > div').forEach((e,i)=>yellow(e,'index-'+(31+i)))
 yellow(one('.h1-light .copy-title'),'index-35 / 36')
 yellow(one('.contact-side .body'),'index-37')
}
if(page==='about'){
 yellow(one('h1 .copy-title'),'about-1')
 yellow(one('.page-hero-note'),'about-3')
 yellow(one('.about-copy .body-lg'),'about-4')
 yellow(one('.about-copy .body'),'about-5')
 yellow(one('.section-note'),'about-19')
 yellow(one('.h1-light .copy-title'),'about-20')
}
if(page==='about'||page==='index'){
 const home=page==='index'
 all('main .stats-band .stat').forEach((e,i)=>{
 const n=(home?16:7)+i*3
 mark(e,page+'-'+n+' 至 '+(n+2))
 })
}
if(page==='about'){
 mark(one('.contact-side .body'),'about-22')
 mark(one('.team-card:has(img[alt="佳佳"]) .staff-bio'),'佳佳')
}
if(page.startsWith('brand-')){
 mark(one('main .intro'),page+'-1')
 all('main .body:not([data-source])').filter(e=>e.textContent.trim().length>15).forEach(e=>mark(e,'系列说明'))
}
if(page==='contact'){
 mark(one('.page-hero-note'),'contact-3')
 mark(one('main .body'),'contact-8')
 mark(one('textarea'),'contact-9')
}
if(page==='showroom'){
 for(const [s,n] of [['.split-quote',4],['.split-text',5]])mark(one(s),'showroom-'+n+'')
 mark(all('main dd')[3],'showroom-9')
 mark(one('main p:has(+ .gallery)'),'陈列说明')
}
if(page==='thanks')mark(one('.page-hero-note'),'thanks-1')
if(page.startsWith('service-')&&page!=='service-events'){
 all('main p').filter(e=>e.textContent.trim().length>15&&/[。；]/.test(e.textContent)).forEach((e,i)=>mark(e,page+' '+(i+1)))
}
if(page==='service-events')mark(one('.events-list'),'展会记录')
marks.sort((a,b)=>a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1)
if (!marks.length) return
const nav=document.createElement('aside')
nav.id='copy-review'
nav.innerHTML='<div id="legend" hidden><b>文案标注</b><p>黄框为本次列出的文案，红框为此前确认的其他文案。</p><a href="index.html?review=1&lang=zh">首页</a>　<a href="about.html?review=1&lang=zh">关于我们</a>　<a href="contact.html?review=1&lang=zh">联系</a>　<a href="showroom.html?review=1&lang=zh">展厅</a></div><div class="controls"><button id="info">标注说明</button><button id="toggle">隐藏标注</button><button id="next">查看标注 · '+marks.length+'</button></div>'
document.body.append(nav)
const info=nav.querySelector('#legend'),next=nav.querySelector('#next')
nav.querySelector('#info').onclick=()=>info.hidden=!info.hidden
let i=-1
function show(on){document.body.classList.toggle('hide-marks',!on);nav.querySelector('#toggle').textContent=on?'隐藏标注':'显示标注'}
nav.querySelector('#toggle').onclick=()=>show(document.body.classList.contains('hide-marks'))
next.onclick=()=>{info.hidden=true;show(true);i=(i+1)%marks.length;marks.forEach(e=>e.classList.remove('reading'));marks[i].classList.add('reading');marks[i].scrollIntoView({block:'center',behavior:'instant'});next.textContent='下一处 · '+(i+1)+'/'+marks.length}

nav.querySelector('.controls').insertAdjacentHTML('afterbegin','<a href="review-all.html" style="align-self:center;padding:4px">汇总</a>')
const target=Number(new URLSearchParams(location.search).get('mark')||1)-1
if(marks.length&&!location.hash&&new URLSearchParams(location.search).has('mark')){
i=Math.max(0,Math.min(marks.length-1,target))-1
next.click()
const chosen=marks[i]
let moved=false
for(const name of ['wheel','touchstart','keydown','pointerdown'])window.addEventListener(name,()=>moved=true,{once:true})
const focusMark=()=>{if(!moved&&marks[i]===chosen)chosen.scrollIntoView({block:'center',behavior:'instant'})}
window.addEventListener('load',focusMark,{once:true})
document.fonts.ready.then(focusMark)
setTimeout(focusMark,800)
}
})()
