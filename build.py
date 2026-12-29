"""src의 글과 틀로 사이트를 만든다: python3 build.py"""
import re,html,pathlib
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
def film(k):
    i,t,n=V[k]
    return f'<figure class="film"><iframe src="https://www.youtube-nocookie.com/embed/{i}?rel=0&amp;playsinline=1" title="{e(t)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><figcaption>{e(t)}, {n}. 그림과 목소리는 AI로 만들었습니다.</figcaption></figure>\n' if i else ''
# 첫 화면
s=(d/'src/home.html').read_text()
s=s.replace('https://claude.ai/artifact/5CKZHTbmisvCi2ERyPkakG','/zarathustra/').replace('src="window.webp"','src="/window.webp"')
s=s.replace('창가 그림도 AI로 그렸습니다. 첫 화면 시안입니다. 영상은 아직 올리지 않아 제목만 보입니다.','창가 그림도 AI로 그렸습니다. 영상은 아직 올리지 않아 제목만 보입니다.')
if ready:
    s=s.replace(' 영상은 아직 올리지 않아 제목만 보입니다.','')
# 이어 듣기 영상은 책 쪽에만 둔다. 첫 화면에는 영상 창을 넣지 않는다
LISTEN='<figure class="film wide"><iframe src="https://www.youtube-nocookie.com/embed/-5qPYlWQ0hc?rel=0&amp;playsinline=1" title="차라투스트라 다섯 장면 이어 듣기" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><figcaption>차라투스트라 다섯 장면 이어 듣기, 7분 20초</figcaption></figure>'
s=s.replace('https://juyeok.cooktalk.blog','/juyeok/')
put('index.html',swap(s,head('읽다 만 고전, 어려워서 덮은 책을 쉽게 다시 읽기','주역, 차라투스트라처럼 이름은 익숙한데 끝까지 읽지 못한 고전을 막힌 데부터 쉬운 우리말로 풀어 읽습니다.','/','website')))
# 차라투스트라
T=(d/'src/zarathustra.html').read_text();css=re.search(r'<style>(.*?)</style>',T,re.S)[1];art=re.search(r'<img src="/zarathustra/window.webp"[^>]*>',T)[0]
font=re.search(r'<link href="https://fonts[^>]*>',T)[0]
css+='''.home{display:inline-flex;min-height:44px;align-items:center;color:inherit;font-size:16px}
footer p{margin:0 0 8px}.bar{background:var(--wall);color:#33251a}.bar div{position:static;max-width:760px;margin:auto;padding:6px 20px;display:flex;flex-wrap:wrap;gap:0 20px}.bar .home{margin:0}
article h1{font-size:clamp(30px,6vw,40px);max-width:none;margin:0 0 20px}article h2{font:600 16px/1.85 "IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:var(--ac);margin:30px 0 4px}.film{margin:0 0 28px}.film iframe{display:block;width:min(100%,320px);aspect-ratio:9/16;border:0;border-radius:12px;background:#000}.film.wide iframe{width:100%;aspect-ratio:16/9}.film.wide figcaption{max-width:none}#video h2{font:700 25px/1.4 "Gowun Batang",Batang,serif;margin:0 0 8px}#video p{margin:0 0 18px}li a span{margin-left:auto;padding-left:16px;color:var(--mut);font-size:15px;font-weight:400;white-space:nowrap}.film figcaption{margin-top:8px;max-width:320px;font-size:15px;color:var(--mut)}nav.rest{margin-top:44px}nav.rest ol{margin:0}nav.rest p{margin:0 0 6px;color:var(--mut)}'''
foot='<footer><p>차라투스트라는 옛 페르시아 예언자의 이름입니다. 니체는 이 이름을 빌려 자기 생각을 들려줄 주인공을 만들었습니다.</p><p>이곳의 글은 독일어 원문을 AI의 도움을 받아 옮기고, 쉬운 우리말로 풀어 쓴 것입니다. 아직 전문가 감수 전입니다. 그림도 AI로 그렸습니다.</p></footer>'
slug=['down','beyond','rope','last-man','three-changes'];P=[]
for b in (d/'src/zarathustra.txt').read_text().split('# ')[1:]:
    L=[x for x in b.strip().split('\n') if x];t,w=L[0].split(' | ');h=o=say=''
    for x in L[1:]:
        if x[0]=='+': h+=f'<p>{e(x[2:])}</p>\n';continue
        k,v=x.split(': ',1)
        if k=='한마디': say=v;h+=f'<p class="say">{e(v)}</p>\n'
        elif k=='원문': o=f'<p lang="de">{e(v)}</p>'
        elif k=='옮김': o+=f'<p>{e(v)}</p>'
        else: h+=f'<h2>{k}</h2>\n<p{" class=ask" if k=="물음" else ""}>{e(v)}</p>\n'
    P.append((t,w,h,o,say))
assert len(P)==len(slug)
def page(h,body): return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{h}\n{font}\n<style>{css}</style></head><body>\n{body}\n</body></html>\n'
def items(cur=-1,sec=0): return ''.join(f'<li><a href="/zarathustra/{slug[i]}/"{" aria-current=page" if i==cur else ""}>{e(p[0])}{f"<span>영상 {V[slug[i]][2]}</span>" if sec else ""}</a></li>' for i,p in enumerate(P))
put('zarathustra/index.html',page(head('나를 넘어서는 차라투스트라, 니체 쉽게 읽기','니체의 『차라투스트라는 이렇게 말했다』 앞부분을 왜 막히는지부터 짚어 쉬운 우리말로 푼 글 다섯 편.','/zarathustra/'),
f'<header><div><a class="home" href="/">읽다 만 고전</a><h1>나를 넘어서는<br>차라투스트라</h1><p>읽다가 덮은 자리를 다섯 편으로 풀었습니다.</p></div>{art}</header>\n<main><nav aria-label="글 목록"><ol>{items(-1,1)}</ol></nav><section id="video"><h2>영상으로 듣기</h2><p>위의 글마다 맨 위에 짧은 영상이 있습니다. 다섯 장면을 이어 들으시려면 아래 영상을 틀어 두세요.</p>{LISTEN}</section>{foot}</main>'))
for i,(t,w,h,o,say) in enumerate(P):
    nx=f'<a class="nx" href="/zarathustra/{slug[i+1]}/">다음 글: {e(P[i+1][0])}</a>' if i+1<len(P) else ''
    put(f'zarathustra/{slug[i]}/index.html',page(head(f'{t}, 차라투스트라 쉽게 읽기',f'{say} 니체의 차라투스트라 {w}을 쉬운 우리말로 풀었습니다.' if w[-1] in '글' else f'{say} 니체의 차라투스트라 {w}장을 쉬운 우리말로 풀었습니다.' if w[-1].isdigit() else f'{say} 니체의 차라투스트라 가운데 {w}를 쉬운 우리말로 풀었습니다.',f'/zarathustra/{slug[i]}/'),
f'<div class="bar"><div><a class="home" href="/">읽다 만 고전</a><a class="home" href="/zarathustra/">나를 넘어서는 차라투스트라</a></div></div>\n<main><article><p class="wh">{e(w)}</p><h1>{e(t)}</h1>\n{film(slug[i])}{h}<details><summary>니체의 독일어 한 문장</summary>{o}</details>{nx}</article>\n<nav class="rest" aria-label="다른 글"><p>다섯 편</p><ol>{items(i)}</ol></nav>{foot}</main>'))
put('404.html',page('<meta name="robots" content="noindex">'+head('없는 쪽입니다, 읽다 만 고전','찾으시는 쪽이 없습니다.','/404.html'),'<main><h1>없는 쪽입니다</h1><p>주소가 바뀌었거나 잘못 적힌 것 같습니다.</p><a class="nx" href="/">첫 화면으로 가기</a></main>'))
# 주역 영상: 쪽 | 유튜브 번호 | 제목 | 길이. 괘 글의 첫 소개 아래에 붙이고, 주역 첫 쪽에는 제목과 링크만 둔다
J=[[x.strip() for x in l.split('|')] for l in (d/'src/juyeok-videos.txt').read_text().splitlines() if l.strip()]
JC='<style>.film{margin:24px 0}.film iframe{display:block;width:min(100%,320px);aspect-ratio:9/16;border:0;border-radius:12px;background:#000}.film figcaption{margin-top:8px;font-size:15px;line-height:1.6;opacity:.85}</style>'
for f in (d/'juyeok').rglob('*.html'):
    x=re.sub(r'<!--film-->.*?<!--/film-->','',f.read_text(),flags=re.S);k=str(f.parent.relative_to(d/'juyeok'))
    for p,i,t,n in J:
        if p==k and i:
            x,c=re.subn(r'(<p class="look">.*?</p>)',lambda m:m[1]+'<!--film-->'+JC+f'<figure class="film"><iframe src="https://www.youtube-nocookie.com/embed/{i}?rel=0&amp;playsinline=1" title="{e(t)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><figcaption>{e(t)}, {n}. 그림과 목소리는 AI로 만들었습니다.</figcaption></figure><!--/film-->',x,count=1,flags=re.S);assert c==1,p
    if k=='.' and all(r[1] for r in J):
        x,c=re.subn(r'<section id="all">',lambda m:'<!--film--><section class="how"><h2>영상으로 듣기</h2><p class="sub1">제목을 누르면 영상이 있는 글로 갑니다. 읽기 힘든 날에는 들어 보세요.</p>'+''.join(f'<a class="bk" href="/juyeok/{p}/"><b>{e(t)}</b><span>{n}</span></a>' for p,i,t,n in J)+'</section><!--/film-->'+m[0],x,count=1);assert c==1
    if 'apple-touch-icon' not in x: x=x.replace('<link rel="icon" href="/favicon.svg" type="image/svg+xml">',ICON,1)
    f.write_text(x)
put('site.webmanifest','{"name":"읽다 만 고전","short_name":"읽다 만 고전","lang":"ko","start_url":"/","display":"browser","background_color":"#fbf6ea","theme_color":"#fbf6ea","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}]}\n')
put('CNAME','gojeon.cooktalk.blog\n');put('.nojekyll','');put('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{p}</loc></url>' for p in ['/','/zarathustra/']+[f'/zarathustra/{x}/' for x in slug]+['/'+str(f.parent.relative_to(d))+'/' for f in sorted((d/'juyeok').rglob('index.html'))])+'</urlset>\n')
put('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#9c4222"/><path d="M16 10c-3-2.4-6.400-2.600-10-2v15c3.600-.6 7-.4 10 2 3-2.400 6.400-2.600 10-2V8c-3.600-.6-7-.4-10 2Z" fill="#fbf6ea"/><path d="M16 10v15" stroke="#9c4222" stroke-width="1.600"/></svg>\n')
