"""페이지 규칙 검사. build.py가 끝에 부른다. 어긋난 쪽이 있으면 멈추고 알려 준다. 규칙은 README의 '페이지 규칙'"""
import re
def run(d):
    cu=(d/'src/댓글/주소.txt').read_text().strip();bad=[];css=set();fonts=set();n=0
    for f in sorted(d.rglob('*.html')):
        p=str(f.relative_to(d));x=f.read_text()
        if p.startswith('src/'): continue
        n+=1
        def no(ok,why):
            if not ok: bad.append(f'{p}: {why}')
        c=re.findall(r'<link href="(/[^"]+\.css[^"]*)"',x);css|=set(c);fonts|=set(re.findall(r'https://fonts\.googleapis\.com/css2[^"]*',x))
        no(len(c)==1 and c[0].startswith('/juyeok/assets/site.css?v='),'공통 스타일 파일 하나만 써야 한다')
        no(x.count('<header class="top">')==1 and x.count('aria-label="보기 설정"')==1 and x.count('<!--ui-->')==1,'머리 띠가 없거나 둘이다')
        no(len(re.findall(r'(?<=src=")/(?:art|look|film)/[^"]+',x))==sum((d/u[1:]).exists() for u in re.findall(r'(?<=src=")/(?:art|look|film)/[^"]+',x)),'없는 그림을 부른다')
        no('<style' not in x,'쪽 안에 스타일을 따로 두면 안 된다');no(not re.search(r'<[^>]+ style="',x),'태그에 스타일을 따로 두면 안 된다')
        no(len(re.findall(r'<h1',x))==1,'큰 제목은 하나')
        def order(*k):
            i=-1
            for a in k:
                j=x.find(a,i+1);no(j>i,f'차례가 다르거나 빠짐: {a}');i=max(i,j)
        no(x.count('<div class="site">')==1,'맨 아래 운영 정보가 없다')
        if p in ('index.html','404.html','about/index.html','privacy/index.html'): continue
        if p.count('/')==1: order('<div class="wn k-','<h1>','<img src="/look/','<p class="lead">','<h2>','<nav class="idx n',*(['<details class="vid"'] if '<details class="vid"' in x else []),'<footer>')  # 영상은 7단계에서 붙으니 없어도 된다
        else:
            order('<header class="top">','aria-label="보기 설정"','<article','<h1','<nav class="pn"','<footer>')
            if 'class="play"' in x: order('<h1','class="look"','<p class="v"><a href="#v">','<details class="fold vid" id="v"','class="play"','<nav class="pn"')
            if not p.startswith('juyeok/'): order('<article class="pg ab"><!--hero--><div class="at k-','<p class="bt">','<h1>','</h1><p class="look">','<img class="big1" src="/art/','<p class="cap">','<h2>','<h2>함께 읽기</h2><div class="qt">','<h2>오해하기 쉬운 곳</h2>','<b>물음.</b>','<h2>이 글의 바탕</h2><dl class="bt0"><div><dt>원문</dt>','<dt>옮긴 곳</dt>','<dt>저희가 쓴 곳</dt>','<nav class="pn"')
        no(x.count('<!--cm-->')==(1 if cu and p.count('/')>1 and p!='juyeok/guide/fixes/index.html' else 0),'댓글 자리가 없거나 잘못 들어갔다')
        if '<!--cm-->' in x: order('<nav class="pn"','<!--cm-->','</article>','<!--more-->','<footer>')
        no('<iframe' not in x,'영상 창을 바로 넣지 않는다');no(x.count('class="play"')<=1,'영상은 한 쪽에 하나')
    if len(css)!=1 or len(fonts)!=1: bad.append(f'스타일이나 글꼴 주소가 쪽마다 다름: {css} {fonts}')
    if bad: raise SystemExit('페이지 규칙에 어긋난 곳\n'+'\n'.join(bad))
    print(f'페이지 규칙 통과, {n}쪽')
