"""src의 글과 틀로 사이트를 만든다: python3 build.py"""
import re,html,pathlib,sys,hashlib;sys.dont_write_bytecode=True
d=pathlib.Path(__file__).resolve().parent;e=html.escape;U='https://gojeon.cooktalk.blog'
# 홈 화면 아이콘: 채널 프로필의 고양이(apple-touch-icon.png, icon-192.png, icon-512.png). 주역 쪽에도 build 때 넣는다
ICON='<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="apple-mobile-web-app-title" content="읽다 만 고전">'
def head(t,desc,path,kind='article'):
    return f'''<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{U}{path}">{ICON}
<meta property="og:site_name" content="읽다 만 고전"><meta property="og:type" content="{kind}"><meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{U}{path}">
<meta property="og:image" content="{U}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'''
def put(p,s): f=d/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s)
def swap(s,h): return re.sub(r'<title>.*?<meta name="viewport"[^>]*>',lambda m:h,s,count=1,flags=re.S)
# 영상: 쪽 | 유튜브 번호 | 제목 | 길이. 번호가 비면 제목만 보인다
V={r[0]:r[1:] for r in ([x.strip() for x in l.split('|')] for l in (d/'src/videos.txt').read_text().splitlines() if l.strip())}
ready=all(v[0] for v in V.values())
# 글의 첫 장면 그림은 #v로 바로 와도 늦지 않게 처음부터 받되 글과 글꼴보다 뒤로 미룬다. 접어 둔 이어 듣기만 펼 때 받는다
# 영상 자리: 첫 장면 그림을 먼저 보여 주고, 눌렀을 때만 유튜브 창을 부른다. 스크립트가 막히면 유튜브로 간다. 그림은 film/<이름>.webp
PLAY='<script>document.querySelector(".play").addEventListener("click",function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();var f=document.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+this.dataset.v+"?autoplay=1&rel=0&playsinline=1";f.title=this.dataset.t;f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;f.referrerPolicy="strict-origin-when-cross-origin";this.replaceWith(f);f.focus()})</script>'
def player(k,i,t,n,wide=0):
    assert (d/f'film/{k}.webp').exists(),f'film/{k}.webp 그림이 없다'
    u=f'https://www.youtube.com/{"watch?v=" if wide else "shorts/"}{i}';w,h=(1280,720) if wide else (704,1280)
    return f'<figure class="film{" wide" if wide else ""}"><a class="play" href="{u}" data-v="{i}" data-t="{e(t)}" aria-label="영상 재생: {e(t)}"><img src="/film/{k}.webp" width="{w}" height="{h}" alt=""{" loading=lazy" if wide else " fetchpriority=low"}><span>영상 재생</span></a><figcaption>{e(t)}, {n}. 그림과 목소리는 AI로 만들었습니다. <a href="{u}">유튜브에서 보기</a></figcaption></figure>{PLAY}'
def film(k):
    i,t,n=V[k]
    return player(k,i,t,n)+'\n' if i else ''
# 첫 화면
s=(d/'src/home.html').read_text()
s=s.replace('https://claude.ai/artifact/5CKZHTbmisvCi2ERyPkakG','/zarathustra/').replace('src="window.webp"','src="/window.webp"')
if ready:
    s=s.replace(' 영상은 아직 올리지 않아 제목만 보입니다.','')
# 이어 듣기 영상은 책 쪽에 접어 둔다. 첫 화면에는 영상 창을 넣지 않는다
LISTEN=player('listen','-5qPYlWQ0hc','차라투스트라 다섯 장면 이어 듣기','7분 20초',1)
# 책장: src/책장.txt에 한 줄을 더하면 표지가 꽂힌다. 여섯 권부터 분야 단추가 저절로 생긴다
R=[[x.strip() for x in l.split('|')] for l in (d/'src/책장.txt').read_text().splitlines() if l.strip() and l[0]!='#']
def cover(r):
    pre,b,w,g,st,c,k,u,say=map(e,r);t=f'<a class="cov" href="{u}"' if u else '<div class="cov"'
    return t+f' data-g="{g}"><span class="c" style="background:{c}"><b><small>{pre}</small> {b}</b><em>{w}</em><img src="/shelf/{k}.webp" alt="" loading="lazy"></span><span class="st">{st}</span><span class="say1">{say}</span>'+('</a>' if u else '</div>')
sh=f'<div class="shelf{" few" if len(R)<4 else ""}" style="--n:{len(R)};--c:4">\n'+'\n'.join(map(cover,R))+'\n</div>'
if len(R)>5:
    G=['']+list(dict.fromkeys(r[3] for r in R))
    sh='<div class="chips" role="group" aria-label="분야 고르기">'+''.join(f'<button data-k="{g}" aria-pressed="{str(not g).lower()}">{g or "모두"} {sum(g in r[3] for r in R)}</button>' for g in G)+'</div>'+sh+"<script>{const q=s=>document.querySelectorAll(s);q('.chips button').forEach(b=>b.onclick=()=>{q('.chips button').forEach(x=>x.setAttribute('aria-pressed',x==b));q('.cov').forEach(c=>c.hidden=!c.dataset.g.includes(b.dataset.k))})}</script>"
assert '<!--책장-->' in s
s=s.replace('<!--책장-->',sh)
s=s.replace('https://juyeok.cooktalk.blog','/juyeok/')
put('index.html',swap(s,head('읽다 만 고전, 어려워서 덮은 책을 쉽게 다시 읽기','주역, 차라투스트라처럼 이름은 익숙한데 끝까지 읽지 못한 고전을 막힌 데부터 쉬운 우리말로 풀어 읽습니다.','/','website')))
# 차라투스트라: 주역 쪽과 같은 스타일 파일(juyeok/assets/site.css), 같은 틀을 쓴다. 따로 스타일을 두지 않는다
sys.path.insert(0,str(d/'src'));import shape
shape.run(d)
def ver(n): return f'/juyeok/assets/{n}?v='+hashlib.sha1((d/'juyeok/assets'/n).read_bytes()).hexdigest()[:8]
COIN=(d/'juyeok/guide/coin/index.html').read_text()
def cut(a,b): i=COIN.index(a);return COIN[i:COIN.index(b,i)+len(b)]
TOP=re.sub(r'<fieldset><legend>한문의.*?</fieldset>','',cut('<header class="top">','</header>'),flags=re.S)
SET=re.search(r'<script>\(function\(d\).*?</script>',COIN,re.S)[0]
FONTS=re.search(r'<link rel="preconnect".*?rel="stylesheet">',COIN,re.S)[0]
def page(h,body,top=''): return f'<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8">{h}\n{SET}\n{FONTS}\n<link href="{ver("site.css")}" rel="stylesheet"></head><body>\n{top}{body}\n<script src="{ver("site.js")}"></script>\n</body></html>\n'
# 책: 틀은 이 함수 하나뿐이다. 새 책은 src/<책>/ 에 차례.txt와 글을 넣고 BOOKS에 한 줄을 더한다
# 본문 줄: '한문: 원문'은 옮긴 글 아래에 나란히, '자료: 파일 | 설명 | 출처 | 출처 주소 | 가로x세로'는 자료 사진과 출처로 넣는다
# 모색(茅塞)은 처럼 한자를 붙인 짧은 말은 줄 끝에서 갈라지지 않게 묶는다
def nb(h): return re.sub(r'(?<![^\s>“「『(])[가-힣]{1,6}\([一-龥豈-﫿]{1,6}\)[가-힣]{0,5}',lambda m:f'<span class="nb">{m[0]}</span>',h)
def line(k,B,x):
    if x.startswith('한문: '): return f'<p class="hm" lang="{B["말"]}">{e(x[4:])}</p>'
    if x.startswith('자료: '):
        f,t,s,u,z=map(e,x[4:].split(' | '));w,h=z.split('x')
        return f'<figure class="pic{" tall" if int(h)>int(w) else ""}"><img src="/{k}/{f}" alt="{t}" loading="lazy" width="{w}" height="{h}"><figcaption>{nb(t)} <a href="{u}" target="_blank" rel="noopener">{s}</a></figcaption></figure>'
    return f'<p>{nb(e(x,quote=False))}</p>'
def book(k,B):
    S=d/'src'/k;P=[]
    for b in (S/'차례.txt').read_text().split('# ')[1:]:
        L=[x for x in b.strip().split('\n') if x];P.append((*L[0].split(' | '),dict(x.split(': ',1) for x in L[1:])))
    foot='<footer>'+''.join(f'<p>{x}</p>' for x in B['끝글'])+'</footer>'
    rows=''.join(f'<a class="bk" href="/{k}/{s}/"><div><b>{e(t)}</b><span>{e(q["한마디"])}</span></div><small>{e(w)}</small></a>' for t,w,s,q in P)
    listen=f'<details class="vid" id="video"><summary>읽기 힘든 날에는 영상으로 듣기, {B["이어 듣기"][0]}</summary>{B["이어 듣기"][1]}</details><script>if(location.hash==="#video")document.getElementById("video").open=true</script>' if B.get('이어 듣기') else ''
    put(f'{k}/index.html',page(head(B['쪽 제목'],B['설명'],f'/{k}/'),f'<main>\n<div class="wn"><div><a class="home" href="/">읽다 만 고전</a><h1>{B["제목"].replace("|","<br>")}</h1><p>{B["부제"]}</p></div><img src="/{k}/window.webp" alt="{B["그림"]}" width="2400" height="1211"></div><p class="lead">{nb(B["소개"])}</p><h2>차례</h2><nav class="idx" aria-label="글 목록">{rows}</nav>{listen}\n</main>{foot}'))
    name=B['제목'].replace('|',' ');top=TOP.replace('<a href="/juyeok/">때를 읽는 주역</a>',f'<a href="/{k}/">{name}</a>')
    for i,(t,w,s,q) in enumerate(P):
        o=''
        for b in (S/f'{s}.txt').read_text().split('## ')[1:]:
            h,*L=[x for x in b.split('\n') if x];o+=f'<h2>{e(h)}</h2>'
            if h=='확인한 글': o+='<ul>'+''.join('<li>{} <a href="{}" target="_blank" rel="noopener">{}</a></li>'.format(*map(e,x.split(' | '))) for x in L)+'</ul>';continue
            if h=='함께 읽기': o+=f'<div class="qt"><p class="lb">{e(q["인용 자리"])}</p><p class="han" lang="{B["말"]}">{e(q["원문"])}</p><p class="ko">{e(q["옮김"])}</p></div>'
            o+=''.join(line(k,B,x) for x in L)+'\n'
            if h=='함께 읽기': o+=f'<h2>오해하기 쉬운 곳</h2><p>{e(q["오해하기 쉬운 곳"])}</p><p><b>물음.</b> {e(q["물음"])}</p>\n'
        up=f'<p class="v"><a href="#v">읽기 힘든 날에는 영상으로 듣기, {V[s][2]}</a></p>' if s in V and V[s][0] else ''
        end=f'<details class="fold vid" id="v" open><summary>영상으로 듣기, {V[s][2]}</summary>{film(s)}</details>' if up else ''
        go=lambda j,x:f'<a href="/{k}/{P[j][2]}/">{x} {e(P[j][0])}</a>' if 0<=j<len(P) else f'<a href="/{k}/">차례</a>'
        put(f'{k}/{s}/index.html',page(head(f'{t}, {B["글 제목"]}',f'{q["한마디"]} {q["부제"]} 우리말로 옮기고 쉽게 풀었습니다.',f'/{k}/{s}/'),f'<main>\n<article class="pg ab"><h1>{e(t)}</h1><p class="look">{e(q["부제"])}</p>{up}<p>{e(q["여는 글"])}</p>\n{o}{end}<nav class="pn">{go(i-1,"이전")}{go(i+1,"다음")}</nav></article>\n</main>{foot}',top))
    return [f'/{k}/']+[f'/{k}/{x[2]}/' for x in P]
BOOKS={'zarathustra':{'제목':'나를 넘어서는|차라투스트라','부제':'읽다가 덮은 자리부터 다시 읽습니다.','말':'de','글 제목':'차라투스트라 쉽게 읽기','쪽 제목':'나를 넘어서는 차라투스트라, 니체 쉽게 읽기',
'설명':'니체의 『차라투스트라는 이렇게 말했다』 앞부분을 우리말로 빠짐없이 옮기고 쉽게 풀어 읽는 글 일곱 편.','그림':'창가에 앉아 해 뜨는 산을 바라보는 고양이',
'소개':'니체가 1883년부터 1885년 사이에 네 부로 나누어 낸 책입니다. 산에서 혼자 살던 차라투스트라가 사람들에게 내려와 겪고 말한 일을 이야기로 적었습니다. 여기서는 책의 앞부분부터 우리말로 옮기고 풀어 읽습니다.',
'이어 듣기':('7분 20초',LISTEN),'끝글':['차라투스트라는 옛 페르시아 예언자의 이름입니다. 니체는 이 이름을 빌려 자기 생각을 들려줄 주인공을 만들었습니다.','이곳의 글은 독일어 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다.']},
'origin':{'제목':'작은 차이가 쌓이는|종의 기원','부제':'비둘기에서 시작해 풀숲에서 끝납니다.','말':'en','글 제목':'종의 기원 쉽게 읽기','쪽 제목':'작은 차이가 쌓이는 종의 기원, 다윈 쉽게 읽기',
'설명':'다윈의 『종의 기원』 1859년 초판에서 다섯 대목, 『인간의 유래』에서 한 편을 골라 문단째 우리말로 옮기고 쉽게 풀어 읽는 글 여섯 편.','그림':'창가에 앞발을 올리고 풀숲의 비둘기를 바라보는 고양이',
'소개':'찰스 다윈이 1859년에 낸 책입니다. 모두 열네 장이라 처음부터 끝까지 읽기가 쉽지 않습니다. 여기서는 책의 줄기가 되는 다섯 대목을 골라, 고른 문단은 빼지 않고 우리말로 옮기고 풀어 읽습니다. 차례로 읽으면 다윈이 생각을 쌓아 간 길이 보입니다. 끝에는 다윈이 뒤에 낸 『인간의 유래』에서 고른 한 편을 곁들였습니다.',
'끝글':['책 전체를 옮긴 것이 아니라 다섯 대목을 골라 옮긴 것입니다. 소제목은 읽기 쉽도록 우리가 붙였습니다. 다윈은 뒤의 판에서 여러 곳을 고쳤고, 여기서는 1859년 초판을 옮겼습니다. 곁들인 『인간의 유래』는 1874년 2판을 옮겼고, 책에 달린 주석은 뺐습니다.','이곳의 글은 영어 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다.']},
'uisan':{'제목':'당연함을 묻는|의산문답','부제':'안다고 믿던 것이 흔들립니다.','말':'zh-Hant','글 제목':'의산문답 쉽게 읽기','쪽 제목':'당연함을 묻는 의산문답, 홍대용 쉽게 읽기',
'설명':'홍대용의 『의산문답』에서 다섯 대목을 골라 우리말로 옮기고 쉽게 풀어 읽는 글 다섯 편.','그림':'창가에 엎드려 단풍 든 산길의 돌문을 바라보는 고양이',
'소개':'조선의 학자 홍대용(1731~1783)이 쓴 책입니다. 오래 공부한 선비 허자가 의무려산에서 실옹을 만나 묻고 답합니다. 사람이 만물보다 귀한지, 땅은 네모난지, 세상의 가운데는 어디인지, 당연하게 여기던 것들이 하나씩 물음이 됩니다.',
'끝글':['책 전체를 옮긴 것이 아니라 다섯 대목을 골라 옮긴 것입니다. 소제목은 읽기 쉽도록 우리가 붙였습니다.','이곳의 글은 한문 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다.']},
'yeolha':{'제목':'다른 세상에 눈뜨는|열하일기','부제':'좁은 데서 넓은 데로 나갑니다.','말':'zh-Hant','글 제목':'열하일기 쉽게 읽기','쪽 제목':'다른 세상에 눈뜨는 열하일기, 박지원 쉽게 읽기',
'설명':'박지원의 『열하일기』에서 다섯 대목을 골라 우리말로 옮기고 쉽게 풀어 읽는 글 다섯 편.','그림':'여름 한옥 마루에서 낮잠 자는 고양이',
'소개':'조선의 선비 박지원(1737~1805)이 1780년 청나라에 다녀와 쓴 여행기입니다. 압록강을 건너 북경으로, 다시 황제의 여름 별장이 있는 열하까지 갑니다. 모두 스물여섯 권이라 어디서부터 읽을지 막막합니다. 여기서는 길을 따라가며 다섯 대목을 골라 옮기고 풀어 읽습니다.',
'끝글':['책 전체를 옮긴 것이 아니라 다섯 대목을 골라 옮긴 것입니다. 소제목은 읽기 쉽도록 우리가 붙였습니다.','이곳의 글은 한문 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다.']},
'gyeokmong':{'제목':'다시 마음먹는|격몽요결','부제':'미뤄 둔 뜻을 오늘 꺼냅니다.','말':'zh-Hant','글 제목':'격몽요결 쉽게 읽기','쪽 제목':'다시 마음먹는 격몽요결, 율곡 이이 쉽게 읽기',
'설명':'율곡 이이의 『격몽요결』 서문과 열 장을 한문 원문과 함께 싣고, 우리말로 옮겨 쉽게 풀어 읽는 글 열 편.','그림':'눈 내린 겨울, 한옥 마루의 고양이',
'소개':'조선의 학자 율곡 이이(1536~1584)가 1577년 섣달에 처음 배우는 사람을 위해 쓴 책입니다. 격몽(擊蒙)은 어둠을 깨뜨려 깨우친다는 말이고, 요결(要訣)은 꼭 필요한 비결이라는 말입니다. 뜻을 세우는 첫 장에서 세상에 나아가는 마지막 장까지 모두 열 장입니다. 한 편에 한 장씩, 우리말로 옮기고 한문 원문을 나란히 실었습니다.',
'끝글':['소제목은 읽기 쉽도록 우리가 붙였습니다.','이곳의 글은 한문 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다.']}}
URLS=[u for k,B in BOOKS.items() for u in book(k,B)]
# 운영 정보: 모든 쪽 맨 아래에 같은 줄을 넣는다. 고칠 곳은 여기 하나뿐이다. 안내 글은 src/안내/
# 상호는 일부러 비워 둔다(이름과 번호만 적기로 함). 채우면 상호와 대표로 나온다. 메일 주소는 첫 화면 안내에만 둔다
OWN={'상호':'','대표':'이도훈','번호':'124-70-08577'}
def fill(x): return x.replace('{메일}','<a href="/#about">첫 화면에 적어 둔 메일</a>').replace('{운영}',f'{OWN["상호"]}에서 운영합니다. 대표는 {OWN["대표"]}입니다.' if OWN['상호'] else f'운영하는 사람은 {OWN["대표"]}입니다.').replace('{이름}',OWN['상호'] or OWN['대표'])
WHO=(f'{OWN["상호"]} <i>대표 {OWN["대표"]}</i>' if OWN['상호'] else f'운영 {OWN["대표"]}')+(f' <i>사업자등록번호 {OWN["번호"]}</i>' if OWN['번호'] else '')
# 개인정보 안내는 누른 자리에 창으로 띄운다. 글은 /privacy/ 한 곳에만 두고 누를 때 가져온다. 못 가져오면 그 쪽으로 간다
POP='<script>'+(d/'src/pop.js').read_text().strip()+'</script>'
# 홈 화면에서 앱처럼 열면 브라우저 단추가 없으므로 아래에 뒤로, 앞으로, 공유를 띄운다. 브라우저로 볼 때는 아무것도 하지 않는다
AJ=(d/'src/app.js').read_text();put('app.js',AJ);APP=f'<script defer src="/app.js?v={hashlib.md5(AJ.encode()).hexdigest()[:8]}"></script>'
SITE=f'''<!--site--><div class="site"><nav aria-label="사이트 안내"><a href="/about/">이 사이트에 대하여</a><a href="/privacy/">개인정보 안내</a><a href="https://www.youtube.com/@ildaman_gojeon">유튜브</a></nav><p>{WHO} <i><a href="/#about">문의</a></i></p><p>© 2026 읽다 만 고전</p></div>{POP}{APP}<!--/site-->'''
for k,t,w in (('about','이 사이트에 대하여, 읽다 만 고전','읽다 만 고전을 누가 어떻게 만드는지, 원문을 어디에서 가져왔는지 적었습니다.'),('privacy','개인정보 안내, 읽다 만 고전','읽다 만 고전이 모으지 않는 것과 기기에만 남는 것을 적었습니다.')):
    put(f'{k}/index.html',page(head(t,w,f'/{k}/'),f'<main><article class="pg ab">{fill((d/f"src/안내/{k}.html").read_text())}<nav class="pn"><a href="/">첫 화면으로 가기</a></nav></article></main><footer></footer>',TOP.replace('<a href="/juyeok/">때를 읽는 주역</a>','<a href="/#books">책장</a>')))
put('404.html',page('<meta name="robots" content="noindex">'+head('없는 쪽입니다, 읽다 만 고전','찾으시는 쪽이 없습니다.','/404.html'),'<main><article class="pg ab"><h1>없는 쪽입니다</h1><p class="look">주소가 바뀌었거나 잘못 적힌 것 같습니다.</p><nav class="pn"><a href="/">첫 화면으로 가기</a></nav></article></main><footer></footer>'))
# 주역 영상: 쪽 | 유튜브 번호 | 제목 | 길이. 글 위에는 링크만, 영상은 글 끝에 붙이고, 주역 첫 쪽에는 접어 둔 목록만 둔다
J=[[x.strip() for x in l.split('|')] for l in (d/'src/juyeok-videos.txt').read_text().splitlines() if l.strip()]
def once(p,r,x):
    x,c=re.subn(p,r,x,count=1,flags=re.S);assert c==1,p
    return x
for f in (d/'juyeok').rglob('*.html'):
    x=re.sub(r'<!--film-->.*?<!--/film-->','',f.read_text(),flags=re.S);k=str(f.parent.relative_to(d/'juyeok'))
    for p,i,t,n in J:
        if p==k and i:
            x=once(r'<p class="look">.*?</p>',lambda m:m[0]+f'<!--film--><p class="v"><a href="#v">읽기 힘든 날에는 영상으로 듣기, {n}</a></p><!--/film-->',x)
            x=once(r'<div class="act">|<nav class="pn"',lambda m:f'<!--film--><details class="fold vid" id="v" open><summary>영상으로 듣기, {n}</summary>{player(p.split('/')[-1],i,t,n)}</details><!--/film-->'+m[0],x)
    if k=='.' and any(r[1] for r in J):
        x=once('<!--vids-->',lambda m:m[0]+'<!--film--><details class="vid"><summary>읽기 힘든 날에는 영상으로 듣기</summary><ul class="ls">'+''.join(f'<li><a href="/juyeok/{p}/#v">{e(t)}<span>{n}</span></a></li>' for p,i,t,n in J if i)+'</ul></details><!--/film-->',x)
    if 'apple-touch-icon' not in x: x=x.replace('<link rel="icon" href="/favicon.svg" type="image/svg+xml">',ICON,1)
    f.write_text(x)
# 댓글: 글이 있는 모든 쪽 끝에 같은 틀로 넣는다. 받는 곳 주소가 비어 있으면 어디에도 넣지 않는다(끄는 법)
C=d/'src/댓글';CU=(C/'주소.txt').read_text().strip();CJ=(C/'댓글.js').read_text();NO={x.strip() for x in (C/'빼는쪽.txt').read_text().splitlines()}
put('comments.js',CJ);CM=(C/'틀.html').read_text().strip().replace('{주소}',CU).replace('{판}',hashlib.md5(CJ.encode()).hexdigest()[:8])
for f in d.rglob('*.html'):
    if 'src' in f.relative_to(d).parts: continue
    x=re.sub(r'<!--site-->.*?<!--/site-->','',f.read_text(),flags=re.S);assert x.count('</footer>')==1,f
    x=re.sub(r'<!--cm-->.*?<!--/cm-->','',x,flags=re.S)
    if CU and '</article>' in x and '<nav class="pn"' in x and f.name=='index.html' and str(f.parent.relative_to(d)) not in NO: x=x.replace('</article>',CM+'</article>',1)
    f.write_text(x.replace('</footer>',SITE+'</footer>'))
put('site.webmanifest','{"name":"읽다 만 고전","short_name":"읽다 만 고전","lang":"ko","start_url":"/","display":"browser","background_color":"#fbf6ea","theme_color":"#fbf6ea","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}]}\n')
put('CNAME','gojeon.cooktalk.blog\n');put('.nojekyll','');put('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{p}</loc></url>' for p in ['/','/about/','/privacy/']+URLS+['/'+str(f.parent.relative_to(d))+'/' for f in sorted((d/'juyeok').rglob('index.html'))])+'</urlset>\n')
put('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#9c4222"/><path d="M16 10c-3-2.4-6.400-2.600-10-2v15c3.600-.6 7-.4 10 2 3-2.400 6.400-2.600 10-2V8c-3.600-.6-7-.4-10 2Z" fill="#fbf6ea"/><path d="M16 10v15" stroke="#9c4222" stroke-width="1.600"/></svg>\n')
import check;check.run(d)
