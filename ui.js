(function(){var D=document,$=function(s){return D.querySelector(s)},P;
function el(t,x,c){var e=D.createElement(t);if(x)e.textContent=x;if(c)e.className=c;return e}
function box(c,l){var w=el('dialog','','pan '+c),i=el('div','','in'),x=el('button','','ib');x.type='button';x.setAttribute('aria-label','닫기');x.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4l16 16M20 4L4 20"/></svg>';x.onclick=function(){w.close()};w.setAttribute('aria-label',l);w.appendChild(i);i.appendChild(x);w.addEventListener('click',function(e){if(e.target.closest('a'))w.close()});D.body.appendChild(w);return[w,i]}
function link(t,u){var li=el('li'),a=el('a',t);a.href=u;li.appendChild(a);return li}
function data(f){if(P)return f(P);fetch(S.dataset.p).then(function(r){return r.json()}).then(function(j){P=j;f(j)}).catch(function(){location.href='/#books'})}
var S=D.currentScript,M,F;
function find(q){data(function(j){if(!F){F=box('fnd','글 찾기');var i=el('input'),u=el('ul');i.type='search';i.placeholder='책 이름이나 글 제목';i.setAttribute('aria-label','글 찾기');F[1].appendChild(i);F[1].appendChild(u);F.i=i;
F.go=function(){var v=i.value.trim();u.textContent='';j.posts.forEach(function(p){if((p.h+' '+p.b+' '+p.g+' '+p.s).indexOf(v)<0)return;var li=link(p.h,p.u);li.firstChild.appendChild(el('small',p.b));u.appendChild(li)});if(!u.firstChild)u.appendChild(el('li','찾는 글이 없습니다. 다른 말로 적어 보세요.'))};i.oninput=F.go}
F.i.value=q||'';F.go();F[0].showModal();F[0].scrollTop=0;if(!q)F.i.focus()})}
function menu(){data(function(j){if(!M){M=box('mnu','차례');var c=el('div','','cols');M[1].appendChild(c);
[['책장',j.books],['갈래',j.kinds],['안내',[['고민으로 고르기','/#ask'],['고전을 읽는 법','/#how'],['소리로 듣기','/#video'],['이 사이트에 대하여','/about/'],['문의','/#about']]]].forEach(function(g){var d=el('div'),u=el('ul');d.appendChild(el('h2',g[0]));g[1].forEach(function(x){var li=typeof x==='string'?link(x,'/#books'):link(x[0],x[1]);if(typeof x==='string')li.firstChild.onclick=function(e){e.preventDefault();M[0].close();find(x)};u.appendChild(li)});d.appendChild(u);c.appendChild(d)})}M[0].showModal()})}
D.addEventListener('click',function(e){var a=e.target.closest('[data-ui]');if(!a||e.ctrlKey||e.metaKey||!window.HTMLDialogElement)return;e.preventDefault();a.dataset.ui==='menu'?menu():find('')});
var b=$('.prg');if(b){var g=function(){var h=D.documentElement;b.style.width=Math.min(100,scrollY/Math.max(1,h.scrollHeight-innerHeight)*100)+'%'};addEventListener('scroll',g,{passive:true});g()}
/* 덮은 곳: 읽던 글과 자리를 이 기기에만 적어 둔다. 첫 화면의 #mid가 읽는다 */
var at=$('main article'),bt=at&&$('.bt a'),pn=at&&at.querySelector('.pn');
if(bt&&pn&&/^\/[^\/]+\/.+/.test(location.pathname)){var tx=function(e){return e.textContent.replace(/[\u3400-\u9fff]+/g,'').replace(/\s+/g,' ').trim()},
L=[].filter.call(at.querySelectorAll('h2,h3,p,li'),function(e){return !e.closest('.cm,.pn')}),me={u:location.pathname,h:tx(at.querySelector('h1')),b:tx(bt)},tm,
get=function(){try{return JSON.parse(localStorage.getItem('mid'))}catch(e){return null}},
save=function(){if(scrollY<300)return;var r,nx;if(pn.getBoundingClientRect().top<innerHeight){nx=[].filter.call(pn.children,function(a){return /^다음/.test(tx(a))})[0];r=nx&&{u:nx.getAttribute('href'),h:tx(nx).replace(/^다음\s*/,''),b:me.b,n:1}}
else{var i=0;while(i<L.length-1&&L[i].getBoundingClientRect().bottom<90)i++;r={u:me.u,h:me.h,b:me.b,i:i}}
try{r?localStorage.setItem('mid',JSON.stringify(r)):localStorage.removeItem('mid')}catch(e){}};
if(location.hash==='#mid'){var o=get(),t=o&&o.u===me.u&&L[o.i];history.replaceState(null,'',me.u);if(t){var go=function(){t.scrollIntoView({block:'start'})};go();if(D.fonts)D.fonts.ready.then(function(){if(Math.abs(t.getBoundingClientRect().top)<innerHeight*2)go()})}}
addEventListener('scroll',function(){if(!tm)tm=setTimeout(function(){tm=0;save()},500)},{passive:true});addEventListener('pagehide',function(){if(tm)save()})}
})()
