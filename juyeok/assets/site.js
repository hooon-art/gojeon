(function(){
var D=document,R=D.documentElement,$=function(s,r){return(r||D).querySelector(s)},A=function(s,r){return[].slice.call((r||D).querySelectorAll(s))};
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function set(k,v){try{v===null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}
function list(k){return(get(k)||'').split(',').filter(Boolean).map(Number)}
function flip(k,n){var l=list(k),i=l.indexOf(n);if(i<0)l.push(n);else l.splice(i,1);set(k,l.length?l.join(','):null);return i<0}
function el(t,x,c){var e=D.createElement(t);if(x)e.textContent=x;if(c)e.className=c;return e}
/* 보기 설정 */
function seg(k,v){A('[data-set="'+k+'"] button').forEach(function(b){b.setAttribute('aria-pressed',b.value===v)})}
function eum(on){R.classList.toggle('noeum',!on);A('.tg').forEach(function(b){b.setAttribute('aria-pressed',on);b.textContent=on?'한글 음 숨기기':'한글 음 보이기'});seg('eum',on?'1':'0')}
function show(){seg('theme',get('theme')||'auto');seg('size',get('size')||'1');eum(get('eum')!=='0')}
function apply(k,v){set(k,v);if(k==='theme'){if(v==='auto')delete R.dataset.theme;else R.dataset.theme=v}if(k==='size')R.dataset.size=v;show()}
show();
D.addEventListener('click',function(ev){var b=ev.target.closest('button'),d=$('.top details');
if(d&&d.open&&!d.contains(ev.target))d.open=false;if(!b)return;
var s=b.closest('[data-set]');if(s){apply(s.dataset.set,b.value);return}
if(b.classList.contains('tg')){apply('eum',get('eum')==='0'?'1':'0');return}
var to=b.dataset.to&&D.getElementById(b.dataset.to);if(to){to.scrollIntoView({block:'start'});if(to.classList.contains('e')){to.classList.remove('hit');void to.offsetWidth;to.classList.add('hit')}}});
D.addEventListener('keydown',function(e){var d=$('.top details');if(e.key==='Escape'&&d&&d.open){d.open=false;$('summary',d).focus()}});
/* 괘 쪽: 읽던 자리, 관심, 읽음 */
var me=+D.body.dataset.gua;
if(me){set('last',me);A('.act button').forEach(function(b){var k=b.dataset.k,on=list(k).indexOf(me)>=0;
function draw(){b.setAttribute('aria-pressed',on);b.textContent=k==='read'?(on?'✓ 읽은 괘':'다 읽었어요'):(on?'★ 관심 괘에 담음':'☆ 관심 괘에 담기')}
draw();b.addEventListener('click',function(){on=flip(k,me);draw()})})}
/* 처음 화면 */
if(!window.JUYEOK)return;var G=JUYEOK.g,T=JUYEOK.t;
var now=new Date(),g=G[Math.floor(Date.UTC(now.getFullYear(),now.getMonth(),now.getDate())/864e5)%64],td=$('#today');
$('.dt',td).textContent=(now.getMonth()+1)+'월 '+now.getDate()+'일, 오늘의 괘';$('.big',td).href=$('.go',td).href=g.u;$('.big',td).setAttribute('aria-label',g.n+'괘 읽기');
A('.big i',td).forEach(function(x,i){x.className=g.l[i]==='1'?'y':'n'});$('.h1 span',td).textContent=g.h;$('.h1 b',td).textContent=' '+g.n+'괘';$('.when',td).textContent=g.w;$('.go',td).textContent=g.n+'괘 읽기';td.hidden=false;
function link(k){var a=el('a',k+'. '+G[k-1].n+'괘');a.href=G[k-1].u;return a}
function rec(){var rd=list('read'),fv=list('fav'),la=+get('last'),box=$('#rec');box.hidden=!(rd.length||fv.length||la);if(box.hidden)return;
var c=$('.rc',box);c.textContent='';function row(t,ks){var p=el('p',t);ks.forEach(function(k,i){if(i)p.appendChild(D.createTextNode(', '));p.appendChild(link(k))});c.appendChild(p)}
$('#cnt').textContent='예순네 괘 가운데 '+rd.length+'괘를 읽었습니다.';$('.meter i',box).style.width=(rd.length/64*100)+'%';
if(la)row('지난번에 읽던 괘: ',[la]);var nx=0;for(var i=1;i<=64&&!nx;i++)if(rd.indexOf(i)<0)nx=i;
if(rd.length&&nx)row('차례로 읽는다면 다음은: ',[nx]);if(!nx)c.appendChild(el('p','예순네 괘를 모두 읽으셨습니다.'));if(fv.length)row('관심 괘: ',fv.sort(function(a,b){return a-b}));
A('.tb li').forEach(function(li,i){var o=$('.mk',li);if(o)o.remove();var m=(fv.indexOf(i+1)>=0?'★':'')+(rd.indexOf(i+1)>=0?'✓':'');if(m){var s=el('span',m,'mk');s.setAttribute('aria-label',(m.indexOf('★')>=0?'관심 괘 ':'')+(m.indexOf('✓')>=0?'읽은 괘':''));li.appendChild(s)}})}
rec();addEventListener('pageshow',function(e){if(e.persisted)rec()});
$('#wipe').addEventListener('click',function(){if(this.dataset.ok){['read','fav','last'].forEach(function(k){set(k,null)});A('.mk').forEach(function(x){x.remove()});rec()}else{this.dataset.ok=1;this.textContent='정말 지우려면 한 번 더 누르세요'}});
/* 찾기 */
var find=JuyeokSearch.make(G,JUYEOK.c),q=$('#q'),r=$('#qr'),n=$('#qn'),h=$('#help');
function keep(v){try{sessionStorage.setItem('q',v)}catch(e){}}
function item(k,why){var li=el('li'),a=el('a'),b=el('b',k+'. '+G[k-1].h+' '+G[k-1].n+'괘');a.href=G[k-1].u;a.appendChild(b);a.appendChild(D.createTextNode(G[k-1].w));if(why)a.appendChild(el('small',why));li.appendChild(a);r.appendChild(li)}
function press(b){A('.chips button').forEach(function(x){x.setAttribute('aria-pressed',x===b)})}
function run(){var v=q.value.trim(),o=find(v);press(null);keep(v);r.textContent='';h.hidden=!o.help;
if(o.help){h.textContent='';function tel(t,x,num,y){h.appendChild(D.createTextNode(x));var a=el('a',t);a.href='tel:'+num;h.appendChild(a);h.appendChild(D.createTextNode(y))}
if(o.help==='life')tel('109','많이 힘드시군요. 지금은 책보다 사람이 먼저입니다. 자살예방상담전화 ','109','에서 하루 스물네 시간 이야기를 들어 줍니다. 몸이 위급하면 119로 전화해 주세요.');
else tel('112','지금 위험하시면 먼저 경찰 ','112','에 알려 주세요. 혼자 견디지 않으셔도 됩니다.')}
if(!v){n.textContent='';return}
o.items.forEach(function(x){item(x.k,x.why.length?x.why.slice(0,3).join(', '):'')});
n.textContent=o.items.length?(o.near?'비슷한 말로 찾았습니다. ':'')+'가까운 순서로 '+o.items.length+'개의 괘입니다.':o.help==='life'?'':'꼭 맞는 괘를 찾지 못했습니다. 다른 말로 적거나 아래 주제에서 골라 보세요.'}
q.addEventListener('input',run);$('#qf').addEventListener('submit',function(e){e.preventDefault();q.blur()});
A('#ex button').forEach(function(b){b.addEventListener('click',function(){q.value=b.textContent;run()})});
A('#th button').forEach(function(b){b.addEventListener('click',function(){q.value='';keep('');h.hidden=true;r.textContent='';if(b.getAttribute('aria-pressed')==='true'){press(null);n.textContent='';return}press(b);T[b.textContent].forEach(function(k){item(k)});n.textContent='‘'+b.textContent+'’에서 읽어 볼 괘입니다.'})});
try{var old=sessionStorage.getItem('q');if(old){q.value=old;run()}}catch(e){}
})();
