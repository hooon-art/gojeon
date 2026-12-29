/* 상황 검색. 브라우저와 점검용 node가 함께 쓴다. */
(function(root){
var CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ',
JUNG=['ㅏ','ㅐ','ㅑ','ㅒ','ㅓ','ㅔ','ㅣㅓ','ㅣㅔ','ㅗ','ㅗㅏ','ㅗㅐ','ㅗㅣ','ㅛ','ㅜ','ㅜㅓ','ㅜㅔ','ㅜㅣ','ㅠ','ㅡ','ㅡㅣ','ㅣ'],
JONG=['','ㄱ','ㄲ','ㄱㅅ','ㄴ','ㄴㅈ','ㄴㅎ','ㄷ','ㄹ','ㄹㄱ','ㄹㅁ','ㄹㅂ','ㄹㅅ','ㄹㅌ','ㄹㅍ','ㄹㅎ','ㅁ','ㅂ','ㅂㅅ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'];
/* 글자를 낱소리로 푼다. 힘들다와 힘든이 같은 줄기로 잡힌다. at = 글자가 시작하는 자리, head = 낱말이 시작하는 자리 */
function jamo(s){var o='',at={},head={},sp=true;for(var i=0;i<s.length;i++){var ch=s[i],c=s.charCodeAt(i)-44032;
if(/[\s.,!?~…'"“”‘’()·]/.test(ch)){sp=true;continue}
at[o.length]=1;if(sp)head[o.length]=1;sp=false;
if(c>=0&&c<11172)o+=CHO[c/588|0]+JUNG[(c%588)/28|0]+JONG[c%28];else o+=ch.toLowerCase()}
var bare=s.replace(/\s+/g,''),words={},pos=0;s.split(/[\s.,!?~…'"“”‘’()·]+/).forEach(function(t){if(!t)return;var a=words;if(a[t]===undefined)a[t]=pos;var u=t.length>1?t.replace(END,''):t;if(u&&a[u]===undefined)a[u]=pos;pos+=len(t)});
return{s:o,at:at,head:head,words:words,bare:bare}}
function len(t){var n=0;for(var i=0;i<t.length;i++){var c=t.charCodeAt(i)-44032;n+=c>=0&&c<11172?1+JUNG[(c%588)/28|0].length+JONG[c%28].length:1}return n}
/* 목숨과 폭력에 관한 말은 괘보다 도움 받을 곳을 먼저 보인다 */
var LIFE=['죽고싶','죽고만싶','죽어버리','죽을래','죽을까','자살','자해','살기싫','살고싶지','그만살','목숨을끊','사라지고싶','없어지고싶','죽는게나','삶을끝','생을마감','세상을떠나고싶'],
HARM=['가정폭력','성폭력','성폭행','성추행','폭행','폭력','학대','스토킹','맞고살','때려요','때립니다','협박'];
var END=/(이라고|라고|이라서|라서|에서|에게|한테|으로|이나|이랑|하고|하다|해요|했다|합니다|스럽다|스러워|하는|되는|되다|돼요|싶다|싶어|싶은|네요|어요|아요|을|를|이|가|은|는|도|만|에|의|와|과|로|랑|요|다)$/;
var STOP={'때':1,'것':1,'일':1,'수':1,'나':1,'내':1,'너무':1,'싶다':1,'싶어':1,'싶은':1,'있다':1,'없다':1,'하는':1,'하고':1,'해야':1,'무엇':1,'사람':1,'어떻게':1,'지금':1,'그':1,'이':1,'더':1,'안':1,'못':1,'요즘':1,'자꾸':1,'계속':1,'정말':1,'진짜':1,'많이':1,'이제':1,'모르겠어':1,'모르겠다':1,'어떤':1,'있는':1,'없는':1,'있을':1,'오늘':1,'할지':1,'한다':1,'된다':1,'했다':1,'말이':1,'말을':1,'일이':1,'일을':1,'가야':1,'받았':1,'하기':1,'길이':1,'않는':1,'오는':1,'있어':1,'없어':1,'없이':1,'그런':1,'이런':1,'이거':1,'위로':1,'아래':1,'생각':1,'마음':1,'나는':1,'나를':1,'내가':1,'나도':1,'않고':1,'같은':1,'모든':1,'뜻이':1,'뜻':1,'괘':1,'줄':1,'가장':1,'함께':1,'되고':1,'모두':1,'아직':1,'때문':1,'우리':1,'저':1,'하지':1,'여러':1,'되지':1,'않을':1,'하나':1};
/* 줄기 표시: ^ 낱말 첫머리에서만, ! 글자가 딱 끝날 때만, = 낱말 전체가 같을 때만(토씨는 뗀다), # 그 말 하나만 쳤을 때만 */
function stem(w){var h=w[0]==='^',e=w[0]==='=',q=w[0]==='#',x=w[w.length-1]==='!';if(h||e||q)w=w.slice(1);if(x)w=w.slice(0,-1);return{t:w,h:h,e:e,q:q,x:x,j:jamo(w).s}}
function find(J,w){if(w.q)return J.bare===w.t?0:-1;if(w.e)return J.words[w.t]===undefined?-1:J.words[w.t];
var p=-1,n=w.j.length;while((p=J.s.indexOf(w.j,p+1))>=0){var b=p+n;if(!J.at[p]||w.h&&!J.head[p])continue;
/* 글자 중간에서 끝나면 남은 받침이 말끝(ㄴㄹㅁㅂㅆ)일 때만 */
if(b<J.s.length&&!J.at[b]&&(w.x||'ㄴㄹㅁㅂㅆㅓㅏ'.indexOf(J.s[b])<0))continue;
/* 짧은 말이 띄어쓰기를 건너 우연히 만들어지는 것을 막는다 */
if(w.t.length<=2&&!J.head[p]){var cross=false;for(var i=p+1;i<b;i++)if(J.head[i])cross=true;if(cross)continue}
return p}return -1}
function lev(a,b){var p=[],i,j;for(j=0;j<=b.length;j++)p[j]=j;for(i=1;i<=a.length;i++){var d=p[0];p[0]=i;for(j=1;j<=b.length;j++){var t=p[j];p[j]=Math.min(p[j]+1,p[j-1]+1,d+(a[i-1]===b[j-1]?0:1));d=t}}return p[b.length]}
function make(guas,concepts){
var C=concepts.map(function(c){return{n:c[0].replace(/^~/,''),z:c[0][0]==='~',g:c[1],w:c[2].map(stem)}});
var ALL=[];C.forEach(function(c){c.w.forEach(function(w){if(w.t.length>1)ALL.push([c,w])})});
function hit(list,J){return list.some(function(w){return find(J,stem(w))>=0})}
function search(q){
q=(q||'').normalize('NFC').trim();var out={items:[],help:null,near:null};if(!q)return out;
var J=jamo(q),score={},why={},exact={};
function add(k,v,w){score[k]=(score[k]||0)+v;if(w){why[k]=why[k]||[];if(why[k].indexOf(w)<0)why[k].push(w)}}
if(hit(LIFE,J))out.help='life';else if(hit(HARM,J))out.help='harm';
/* 이름과 번호 */
var bare=q.replace(/\s+/g,''),m=/^(\d{1,2})(번|번째)?(괘)?$/.exec(bare);
guas.forEach(function(g){
if(m&&+m[1]===g.k){add(g.k,100);exact[g.k]=1}
if(bare===g.n||bare===g.n+'괘'||bare===g.f||bare===g.f+'괘'||bare===g.h||bare===g.h+'卦'||bare===g.fh){add(g.k,100);exact[g.k]=1}});
/* 원문의 이름난 구절: 소리나 한자로 */
guas.forEach(function(g){(g.p||[]).forEach(function(p){if(bare.indexOf(p[0])>=0&&p[0].length>2||bare===p[0]||bare.indexOf(p[1])>=0)add(g.k,60,p[0])})});
if(m)return fin();
if(out.help!=='life'){
/* 상황 말: 겹치면 긴 쪽만 남긴다 */
var hits=[];C.forEach(function(c){c.w.forEach(function(w){var p=find(J,w);if(p>=0)hits.push({c:c,a:p,b:p+w.j.length})})});
hits=hits.filter(function(h){return !hits.some(function(o){return o.a<=h.a&&o.b>=h.b&&(o.b-o.a)>(h.b-h.a)})});
if(hits.some(function(h){return !h.c.z}))hits=hits.filter(function(h){return !h.c.z});var best={};hits.forEach(function(h){var k=h.c.n,l=h.b-h.a;if(!best[k]||best[k].l<l)best[k]={l:l,c:h.c}});
Object.keys(best).forEach(function(k){var b=best[k],f=1+Math.min(b.l,16)/16;b.c.g.forEach(function(g,i){add(g,(10-i*1.6)*f,k)})});
/* 괘 글에서 바로 찾기 */
q.split(/[\s.,!?~]+/).forEach(function(t){if(!t||STOP[t])return;var r=t;if(r.length>2)r=r.replace(END,'');if(r.length>2)r=r.replace(END,'');if(r.length<2&&r!==t)r=t;if(STOP[r])return;
var han=/[\u4e00-\u9fff]/.test(r);if(r.length<3&&!han)return;var few=hits.length>0;
guas.forEach(function(g){if(g.w.indexOf(r)>=0)add(g.k,few?2:8,few?'':'‘'+r+'’');else if(r.length>1&&g.s.indexOf(r)>=0)add(g.k,few?1:4,few?'':'‘'+r+'’');if((g.h+g.fh).indexOf(r)>=0)add(g.k,20)})});
/* 구절의 한 토막(표변, 항룡)만 쳤을 때 */
if(!Object.keys(score).length&&bare.length>1)guas.forEach(function(g){(g.p||[]).forEach(function(p){if(p[0].indexOf(bare)>=0||p[1].indexOf(bare)>=0)add(g.k,20,p[0])})});
/* 아무것도 없으면 비슷하게 생긴 말로 */
if(!Object.keys(score).length){var top=null;q.split(/\s+/).concat([bare]).forEach(function(t){var j=jamo(t).s;ALL.forEach(function(x){var a=x[1].j;if(a.length<9||j.length<8||a[0]!==j[0])return;for(var n=a.length-1;n<=a.length+1;n++){var d=lev(j.slice(0,n),a);if(d<=1&&(!top||d<top.d||d===top.d&&a.length>top.l))top={d:d,l:a.length,c:x[0]}}})});
if(top){out.near=top.c.n;top.c.g.forEach(function(g,i){add(g,10-i*1.6,top.c.n)})}}
}
return fin();
function fin(){var a=Object.keys(score).map(function(k){return{k:+k,v:score[k],why:why[k]||[]}}).sort(function(x,y){return y.v-x.v||x.k-y.k});
if(Object.keys(exact).length)a=a.filter(function(x){return exact[x.k]});
var mx=a.length?a[0].v:0;out.items=a.filter(function(x){return x.v>=mx*.28}).slice(0,8);return out}}
return search}
var api={make:make,jamo:jamo};if(typeof module!=='undefined')module.exports=api;else root.JuyeokSearch=api;
})(this);
