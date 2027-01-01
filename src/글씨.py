"""제목 글씨(함렛 800)를 웹용으로 줄인다. OFL. fonttools와 brotli가 있어야 돈다.
쓰는 법: python3 src/글씨.py <함렛 800 파일>. 파일은 구글 글꼴의 Hahmlet을 굵기 800으로 굳힌 것(fontTools.varLib.instancer). 지금 사이트에 나오는 글자를 a에, 나머지를 b에 담는다.
새 글에 a에 없는 글자가 나오면 b를 저절로 받으므로, 글을 더할 때마다 돌릴 필요는 없다"""
import sys,re,pathlib
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.boundsPen import BoundsPen
d=pathlib.Path(__file__).resolve().parent.parent;css=''
H=re.compile(r'<(h[123]|b|dt|button)\b[^>]*>(.*?)</\1>|<p class="(?:ko|say2|mt|ask0|look|q|d|lg|no)"[^>]*>(.*?)</p>|<text[^>]*>(.*?)</text>',re.S)
use=set(map(chr,range(32,127)))|set('“”‘’·…')
for f in d.rglob('*.html'):
    if 'src' in f.relative_to(d).parts: continue
    for m in H.finditer(f.read_text()): use|=set(re.sub('<[^>]+>','',m[2] or m[3] or m[4] or ''))
use={ord(c) for c in use}
def rng(s):
    o=[];s=sorted(s)
    for c in s:
        if o and c==o[-1][1]+1: o[-1][1]=c
        else: o.append([c,c])
    return ','.join(f'U+{a:X}' if a==b else f'U+{a:X}-{b:X}' for a,b in o)
for name,p in zip(('hahmlet',),sys.argv[1:]):
    F=TTFont(p);M=F.getBestCmap();G=F.getGlyphSet()  # 그림이 빈 글자는 빼서 다른 글씨체로 나오게 한다
    def ink(c):
        b=BoundsPen(G);G[M[c]].draw(b);return b.bounds or chr(c).isspace()
    cs={c for c in M if (c<0x3400 or 0xAC00<=c<=0xD7A3 or c in use) and ink(c)};print(name,'쓰지만 없는 글자:',''.join(sorted(map(chr,use-cs)))[:200])
    for part,s in (('b',cs-use),('a',cs&use)):
        t=TTFont(p);o=subset.Options();o.flavor='woff2';o.layout_features=['*'];S=subset.Subsetter(o);S.populate(unicodes=s);S.subset(t);t.flavor='woff2';t.save(d/f'look/{name}-{part}.woff2')
        css+=f'@font-face{{font-family:{name.title()};src:url(/look/{name}-{part}.woff2) format("woff2");font-weight:400 700;font-display:swap;unicode-range:{rng(s) if part=="a" else "U+20-33FF,U+AC00-D7A3"}}}\n'
(d/'src/글씨.css').write_text(css)
