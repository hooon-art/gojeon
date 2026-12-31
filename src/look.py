"""모든 쪽에 새 모습(2026-12-31)을 입힌다. build.py가 끝에 부른다. 몇 번을 돌려도 같은 결과가 나온다.
머리 띠, 글 위 큰 그림과 책 이름표, 주역 첫 쪽의 그림 차례, 글 끝의 '이어서 읽기', 찾기용 posts.json"""
import re,html,json,hashlib,urllib.parse
e=html.escape
def rows(p): return [[y.strip() for y in l.split(' | ')] for l in p.read_text().splitlines() if l.strip() and l[0]!='#']
def card(p,tags,cls=''):
    im=f'<span class="im"><img src="/art/s/{p["i"]}.webp" alt="" loading="lazy" width="720" height="480"></span>'
    return f'<a class="bk{cls}" href="{p["u"]}">{im}<small>{"".join(f"<i>{e(t)}</i>" for t in tags)}</small><div><b>{e(p["h"])}</b><span>{e(p["s"])}</span></div></a>'
def text(x): return html.unescape(re.sub('<[^>]+>','',x)).strip()
class Look:
    def __init__(s,d,books,shelf):
        s.d=d;s.pic={r[0]:r[1:] for r in rows(d/'src/자료.txt')};s.P={};s.shelf=shelf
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
    def home(s,t):
        first=[r[0] for r in rows(s.d/'src/첫화면글.txt')];s.first=first
        sh=''.join(f'<a class="bk" href="{e(u)}"><span class="im"><img src="/shelf/{k}-w.webp" alt="" loading="lazy" width="1000" height="667"></span><small><i>{e(g)}</i><i>{e(w)}</i><i>{e(st.replace(" 읽기",""))}</i></small><div><b>{e(pre)} {e(b)}</b><span>{e(say)}</span></div></a>' for pre,b,w,g,st,c,k,u,say in s.shelf if u)
        for a,b in (('<!--글-->',f'<nav class="idx n4" aria-label="한 편씩 읽기">{s.cards(first)}</nav>'),('<!--책장-->',f'<nav class="idx n3" aria-label="책장">{sh}</nav>')):
            assert a in t,a;t=t.replace(a,b)
        return t
    def run(s):
        d=s.d;j=json.dumps(dict(books=[[v,f'/{k}/'] for k,v in s.full.items()],kinds=list(dict.fromkeys(s.kind.values())),posts=[{k:p[k] for k in 'hsbgu'} for p in s.P.values()]),ensure_ascii=False,separators=(',',':'))
        (d/'posts.json').write_text(j+'\n');u=(d/'src/ui.js').read_text();(d/'ui.js').write_text(u);v=lambda t:hashlib.md5(t.encode()).hexdigest()[:8]
        UI=f'<!--ui--><script src="/ui.js?v={v(u)}" data-p="/posts.json?v={v(j)}"></script><!--/ui-->'
        SV='<svg viewBox="0 0 24 24" aria-hidden="true">'
        for f in sorted(d.rglob('*.html')):
            if 'src' in f.relative_to(d).parts: continue
            p=str(f.parent.relative_to(d));x=f.read_text();k=p.split('/')[0]
            for m in ("hero",'hend','more','ui','cap'): x=re.sub(f'<!--{m}-->.*?<!--/{m}-->','',x,flags=re.S)
            old=re.search(r'<header class="top">.*?</header>',x,re.S);box=re.search(r'<div class="set">.*</div>(?=</details>)',old[0],re.S)[0] if old else s.set if k!='juyeok' else s.eum
            read='<article' in x and p.count('/')>0
            top=f'<header class="top"><div><a class="ib" href="/#books" data-ui="menu" role="button" aria-label="차례 펴기">{SV}<path d="M2 6h20M2 12h20M2 18h20"/></svg></a><a class="nm" href="/">읽다 만 고전</a><nav aria-label="도구"><details><summary aria-label="보기 설정">가</summary>{box}</details><a class="ib" href="/#books" data-ui="find" role="button" aria-label="글 찾기">{SV}<circle cx="10.5" cy="10.5" r="7.5"/><path d="M16 16l6 6"/></svg></a></nav></div>{"<i class=prg></i>" if read else ""}</header>'
            x=x.replace(old[0],top,1) if old else re.sub(r'(<body[^>]*>)\n*',lambda m:m[1]+'\n'+top+'\n',x,count=1)
            if p=='juyeok':
                x,n=re.subn(r'<nav class="idx.*?</nav>',lambda m:s.idx(['juyeok/'+r[0] for r in rows(d/'src/juyeok-first.txt')],'처음 읽을 글'),x,count=1,flags=re.S);assert n
            if read:
                tag=f'<p class="bt"><a href="/{k}/">{e(s.full[k])}</a></p>';c=s.pic.get(p)
                if c:
                    im=f'<img src="/art/{c[0]}.webp" alt="" width="1500" height="1000" fetchpriority="high">'
                    cap=f'<p class="cap">{e(c[1])} <a href="{e(c[2]) if c[2].startswith("https:") else "https://commons.wikimedia.org/wiki/File:"+urllib.parse.quote(c[2].replace(" ","_"))}" target="_blank" rel="noopener">{e(c[3]) if len(c)>3 else "위키미디어 공용"}</a></p>'
                if c and 'class="hd"' not in x:
                    x,n=re.subn(r'(<article[^>]*>)(<h1>.*?</h1><p class="look">.*?</p>)',lambda m:f'{m[1]}<!--hero--><div class="hero">{im}<div class="t">{tag}<!--/hero-->{m[2]}<!--hend--></div></div>{cap}<!--/hend-->',x,count=1,flags=re.S);assert n,p
                else: x=re.sub(r'(<article[^>]*>)',lambda m:m[1]+'<!--hero-->'+(f'<div class="hero no">{im}</div>{cap}' if c else '')+tag+'<!--/hero-->',x,count=1)
                r=[q for q in s.first if s.P[q]['k']!=k];i=int(v(p),16)%len(r);r=(r+r)[i:i+4]
                x=x.replace('</article>',f'</article><!--more--><section class="more"><h2>이어서 읽기</h2><p class="d">다른 책에서 고른 글</p><nav class="idx n4" aria-label="이어서 읽기">{s.cards(r)}</nav></section><!--/more-->',1)
            if p!='.' or f.name!='index.html': x=x.replace('<!--site--><div class="site">','<!--site--><div class="site"><p class="mt">덮은 것은 당신 탓이 아닙니다</p>',1)
            f.write_text(x.replace('</body>',UI+'</body>'))
