"""주역 쪽을 「읽다 만 고전」의 책 짜임새로 맞춘다. build.py가 부른다. 이미 맞춘 쪽은 건너뛴다"""
import re,html,hashlib,shutil
M='<!--shaped-->'
FONT='https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&amp;family=IBM+Plex+Sans+KR:wght@400;600&amp;family=Noto+Serif+KR:wght@500;700&amp;display=swap'
def one(p,r,x):
    x,n=re.subn(p,r,x,count=1,flags=re.S);assert n==1,p
    return x
def index(x,first):
    td=re.search(r'<div id="today".*?</div></div></div></div>',x,re.S)[0][:-12]
    rows=''.join(f'<a class="bk" href="/juyeok/{p}/"><div><b>{html.escape(t)}</b><span>{html.escape(y)}</span></div><small>{html.escape(w)}</small></a>' for p,t,y,w in first)
    x=one(r'<header class="top">.*?</header>',lambda m:'',x)
    x=one(r'<div class="hero">.*?</div></div></div></div>\n?',lambda m:'<div class="wn"><div><a class="home" href="/">읽다 만 고전</a><h1>때를 읽는<br>주역</h1><p>앞날을 맞히기보다, 지금을 헤아리는 책.</p></div><img src="/juyeok/window.webp" alt="창가에 앉아 달 뜨는 강과 산을 올려다보는 고양이" width="2400" height="1211"></div><p class="lead">아주 오래 읽혀 온 동아시아의 고전입니다. 예순네 개의 그림마다 사람이 겪는 한때를 적었습니다. 여기서는 한문 원문을 모두 옮기고, 옛사람들의 풀이와 함께 오늘의 말로 읽습니다.</p><h2>처음이라면 이 다섯 편부터</h2><nav class="idx" aria-label="처음 읽을 글">'+rows+'</nav><!--vids-->'+td,x)
    x=one(r'<p class="cr">.*?</p>\n?',lambda m:'',x)
    a,b=x.split('<!--vids-->');b=re.sub(r'<p class="lead">.*?</p>\n?','',b,count=1,flags=re.S)
    return a+'<!--vids-->'+b
def gua(x):
    m=re.search(r'<p class="say">(.*?)</p>',x);x=x.replace(m[0],'',1)
    x=re.sub(r'<h2>쉬운 풀이.*?</h2>','<h2>여섯 줄을 쉽게</h2>',x)
    x=one(r'(<section class="ez")',lambda k:f'<p class="say2">{m[1]}</p>'+k[1],x)
    x=re.sub(r'<nav class="bar".*?</nav>\n?','',x,flags=re.S)
    S=re.findall(r'<section id="[abcdf]\d+".*?</section>',x,re.S);d={re.search(r'id="(\w)',s)[1]:s for s in S};at=x.index(S[0])
    for s in S:x=x.replace(s,'',1)
    ex=re.search(r'<details><summary>확인한 글.*?</details>',x,re.S);tail=ex[0].replace('<details>','<details class="fold">',1) if ex else ''
    if ex:x=x.replace(ex[0],'',1)
    N={'c':'옛 주석이 갈리는 곳','f':'철학자들의 읽기','d':'낱말 풀이'}
    b=d.get('a','').replace('<h2>원문과 번역</h2>','<h2 class="bm">본문</h2>')+d.get('b','').replace('<h2>해설 <small>우리가 쓴 글</small></h2>','<h2>함께 읽기</h2>')+''.join(f'<details class="fold"><summary>{N[k]}</summary>{d[k]}</details>' for k in 'cfd' if k in d)+tail
    return x[:at]+b+x[at:]
def run(d):
    J=d/'juyeok';c=J/'assets/site.css';s=c.read_text().split('/*shape*/')[0]+(d/'src/juyeok.css').read_text();c.write_text(s);v=hashlib.sha1(s.encode()).hexdigest()[:8]
    shutil.copy(d/'src/juyeok-window.webp',J/'window.webp')
    first=[[y.strip() for y in l.split('|')] for l in (d/'src/juyeok-first.txt').read_text().splitlines() if l.strip()]
    for f in J.rglob('index.html'):
        x=re.sub(r'site\.css\?v=\w+','site.css?v='+v,f.read_text())
        if M not in x:
            x=re.sub(r'<!--film-->.*?<!--/film-->','',x,flags=re.S)
            x=one(r'https://fonts\.googleapis\.com/css2[^"]*',lambda m:FONT,x)
            x=x.replace('<a href="/juyeok/#find">찾기</a><a href="/juyeok/#all">64괘</a>','<a href="/juyeok/">때를 읽는 주역</a>')
            if f.parent==J:x=index(x,first)
            elif f.parent.parent.name=='gua':x=gua(x)
            x=x.replace('‘다르게 읽기’','‘옛 주석이 갈리는 곳’')
            x=x.replace('원문과 번역, 해설, 다르게 읽기, 철학자들의 읽기','본문, 함께 읽기, 옛 주석이 갈리는 곳, 철학자들의 읽기')
            x=x.replace('</body>',M+'</body>')
        # 첫 쪽 아래 글 목록의 한 줄 설명도 마침표로 끝낸다
        if f.parent==J:x=re.sub(r'(<b>[^<]*</b><span>[^<]*[^<.?!])(</span></a>)',r'\1.\2',x)
        f.write_text(x)
