"""모든 쪽에 새 모습(2027-01-01, 책장과 책갈피와 옛 그림)을 입힌다. build.py가 끝에 부른다. 몇 번을 돌려도 같은 결과가 나온다.
머리 띠, 책과 글 머리의 책갈피(책 이름, 제목, 그림), 글의 자료 그림, 주역 첫 쪽의 그림 차례, 글 끝의 '이어서 읽기', 찾기용 posts.json"""
import re,html,json,hashlib,urllib.parse
from 책장그림 import hero,tower
e=html.escape
def rows(p): return [[y.strip() for y in l.split(' | ')] for l in p.read_text().splitlines() if l.strip() and l[0]!='#']
def card(p,tags,cls=''):
    im=f'<span class="im"><img src="/art/s/{p["i"]}.webp" alt="" loading="lazy" width="720" height="480"></span>'
    return f'<a class="bk{cls}" href="{p["u"]}">{im}<small>{"".join(f"<i>{e(t)}</i>" for t in tags)}</small><div><b>{e(p["h"])}</b><span>{e(p["s"])}</span></div></a>'
def text(x): return html.unescape(re.sub('<[^>]+>','',x)).strip()
def vert(q):  # 세로쓰기: 따옴표 대신 방점, 쉼표 대신 줄 바꿈. 낱말 사이는 빈칸 크기가 아니라 <u>의 여백으로 벌린다(아이폰에서 글자가 겹쳤다)
    w=lambda l:' '.join('<u>'+re.sub('“(.+?)”',r'<em>\1</em>',e(a))+'</u>' for a in l.rstrip(',').split())
    return ' '.join(f'<i>{w(l)}</i>' for l in q.replace('\u2060','').split('/'))
class Look:
    def __init__(s,d,books,shelf):
        s.d=d;s.pic={r[0]:r[1:] for r in rows(d/'src/자료.txt')};s.P={};s.shelf=shelf;s.bk={r[0]:r[1:] for r in rows(d/'src/책그림.txt')}
        s.kind={r[6]:r[3] for r in shelf};s.name={r[6]:r[1] for r in shelf};s.full={r[6]:r[0]+' '+r[1] for r in shelf}
        for k,ps in books.items():
            for t,w,g,q in ps: s.add(f'{k}/{g}',k,t,q['한마디'],w)
        for p,t,y,w in rows(d/'src/juyeok-first.txt'): s.add('juyeok/'+p,'juyeok',t,y,w)
        for f in sorted((d/'juyeok').rglob('index.html')):
            p=str(f.parent.relative_to(d))
            if p=='juyeok' or p in s.P or p.endswith('fixes'): continue
            x=f.read_text();m=re.search(r'<h1[^>]*>(.*?)</h1>',x,re.S);l=re.search(r'<p class="say2">(.*?)</p>',x) or re.search(r'<p class="look">(.*?)</p>',x,re.S)
            n=re.search(r'<p class="no">(\d+)번째',x);t=text(m[1]);s.add(p,'juyeok',f'{n[1]}. {t}' if n else t,text(l[1]) if l else '','')
    def add(s,p,k,t,y,w): s.P[p]=dict(h=t,s=y,b=s.name[k],g=s.kind[k],k=k,w=w,u=f'/{p}/',i=s.pic.get(p,[''])[0])
    def cards(s,ps,own=False): return ''.join(card(s.P[p],[s.P[p]['w']] if own else [s.P[p]['g'],s.P[p]['b']]) for p in ps)
    def idx(s,ps,label='글 목록'): return f'<nav class="idx n{ {5:5,6:3,7:4,10:5}.get(len(ps),4)}" aria-label="{label}">{s.cards(ps,True)}</nav>'
    def scene(s,k,alt='',lazy=''):
        return f'<span class="f f-{s.bk[k][2]}"><img src="/look/{s.bk[k][2]}.webp" alt="{e(alt)}"{lazy}></span>'
    def home(s,t,listen):
        s.first=[r[0] for r in rows(s.d/'src/첫화면글.txt')];lz=' loading="lazy"'
        url={r[6]:r[7] for r in s.shelf}
        sh=''.join(f'<a href="{url[k]}"><b>{vert(b[0])}</b> <span>{e(s.name[k])}</span></a>' for k,b in s.bk.items())
        w=''.join(f'<a href="/{p}/"><b>{e(a)}</b><span>{e(s.P[p]["h"])} <i>{e(s.P[p]["b"])}</i></span><img src="/art/s/{s.P[p]["i"]}.webp" alt="" width="720" height="480" loading="lazy"></a>' for a,p in rows(s.d/'src/고민.txt'))
        for a,b in (('<!--고민-->',w),('<!--책장-->',f'<nav class="six" aria-label="책장">{sh}</nav>'),('<!--듣기-->',listen),('<!--그림책장-->',hero()),('<!--책탑-->',tower())):
            assert a in t,a;t=t.replace(a,b)
        return t
    def run(s):
        d=s.d;j=json.dumps(dict(books=[[v,f'/{k}/'] for k,v in s.full.items()],kinds=list(dict.fromkeys(s.kind.values())),posts=[{k:p[k] for k in 'hsbgu'} for p in s.P.values()]),ensure_ascii=False,separators=(',',':'))
        (d/'posts.json').write_text(j+'\n');u=(d/'src/ui.js').read_text();(d/'ui.js').write_text(u);v=lambda t:hashlib.md5(t.encode()).hexdigest()[:8]
        UI=f'<!--ui--><script src="/ui.js?v={v(u)}" data-p="/posts.json?v={v(j)}"></script><!--/ui-->'
        PL='<link rel="preload" href="/look/danjung-a.woff2" as="font" type="font/woff2" crossorigin>'
        SV='<svg viewBox="0 0 24 24" aria-hidden="true">'
        for f in sorted(d.rglob('*.html')):
            if 'src' in f.relative_to(d).parts: continue
            p=str(f.parent.relative_to(d));x=f.read_text();k=p.split('/')[0]
            for m in ("hero",'hend','more','ui','cap'): x=re.sub(f'<!--{m}-->.*?<!--/{m}-->','',x,flags=re.S)
            old=re.search(r'<header class="top">.*?</header>',x,re.S);box=re.search(r'<div class="set">.*</div>(?=</details>)',old[0],re.S)[0] if old else s.set if k!='juyeok' else s.eum
            read='<article' in x and p.count('/')>0
            top=f'<header class="top"><div><a class="nm" href="/">읽다 만 고전</a><nav aria-label="도구"><a class="tx" href="/#ask">고민으로</a><a class="tx" href="/#books">책으로</a><a class="tx" href="/#video">소리로</a><details><summary aria-label="보기 설정">가<b>+</b></summary>{box}</details><a class="ib" href="/#books" data-ui="find" role="button" aria-label="글 찾기">{SV}<circle cx="10.5" cy="10.5" r="7.5"/><path d="M16 16l6 6"/></svg></a><a class="ib" href="/#books" data-ui="menu" role="button" aria-label="차례 펴기">{SV}<path d="M2 6h20M2 12h20M2 18h20"/></svg></a></nav></div>{"<i class=prg></i>" if read else ""}</header>'
            x=x.replace(old[0],top,1) if old else re.sub(r'(<body[^>]*>)\n*',lambda m:m[1]+'\n'+top+'\n',x,count=1)
            if p=='juyeok':
                x,n=re.subn(r'<nav class="idx.*?</nav>',lambda m:s.idx(['juyeok/'+r[0] for r in rows(d/'src/juyeok-first.txt')],'처음 읽을 글'),x,count=1,flags=re.S);assert n
            if read:
                tag=f'<p class="bt"><a href="/{k}/">{e(s.full[k])}</a></p>';c=s.pic.get(p);fig=pic=''
                if c:
                    u=c[2] if c[2].startswith('https:') else 'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(c[2].replace(' ','_'))
                    pic=f'<img class="big1" src="/art/{c[0]}.webp" alt="" width="1500" height="1000" fetchpriority="high">'
                    cap=f'{e(c[1])} <a href="{e(u)}" target="_blank" rel="noopener">{e(c[3]) if len(c)>3 else "위키미디어 공용"}</a>'
                    fig=f'<figure class="pic src">{pic}<figcaption>{cap}</figcaption></figure>' if 'class="hd"' in x else f'<p class="cap">{cap}</p>'
                if 'class="hd"' in x: at,T,z=f'<div class="at gua k-juyeok">{tag}',r'<header class="hd">.*?</header>','</div>'
                else: at,T,z=f'<div class="at k-{k}"><div>{tag}',r'<h1>.*?</h1><p class="look">.*?</p>' if 'class="pg ab"' in x else r'(?:<p class="no"[^>]*>[^<]*</p>)?<h1>.*?</h1>',f'</div>{pic or s.scene(k)}</div>'
                x,n=re.subn(r'(<article[^>]*>)(\s*'+T+')',lambda m:f'{m[1]}<!--hero-->{at}<!--/hero-->{m[2]}<!--hend-->{z}{fig}<!--/hend-->',x,count=1,flags=re.S);assert n,p
                r=[q for q in s.first if s.P[q]['k']!=k];i=int(v(p),16)%len(r);r=(r+r)[i:i+4]
                x=x.replace('</article>',f'</article><!--more--><section class="more"><h2>이어서 읽기</h2><p class="d">다른 책에서 고른 글</p><nav class="idx n4" aria-label="이어서 읽기">{s.cards(r)}</nav></section><!--/more-->',1)
            elif '<article' in x:  # 안내 쪽과 없는 쪽
                x,n=re.subn(r'(<article[^>]*>)(\s*<h1>.*?</h1><p class="look">.*?</p>)',lambda m:f'{m[1]}<!--hero--><div class="at ca"><div><!--/hero-->{m[2]}<!--hend--></div></div><!--/hend-->',x,count=1,flags=re.S);assert n,p
            elif k in s.bk:  # 책 첫 쪽: 옛 그림과 물음 하나
                x=re.sub(r'<p class="q">.*?</p>','',x)
                x,n=re.subn(r'<div class="wn[^"]*">(<div>.*?)(</div>)(?:<img[^>]*>|<span class="[pf][^"]*">.*?</span>)(</div>)',lambda m:f'<div class="wn k-{k}">{m[1]}<p class="q">{e(s.bk[k][0].replace("/"," "))}</p>{m[2]}{s.scene(k,s.bk[k][3])}{m[3]}',x,count=1,flags=re.S);assert n,p
            x=x.replace(PL,'').replace('<link href="/juyeok/assets/site.css',PL+'<link href="/juyeok/assets/site.css',1)
            if p!='.' or f.name!='index.html': x=x.replace('<!--site--><div class="site">','<!--site--><div class="site"><p class="mt">덮은 것은 당신 탓이 아닙니다</p>',1)
            f.write_text(x.replace('</body>',UI+'</body>'))
