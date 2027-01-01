"""첫 화면의 책장. 특정 책은 없다. 책은 정해진 난수로 그려 늘 같은 모습이고, 빈자리에 제목과 사람과 고양이가 들어간다.
줄: (위, 선반, [(왼쪽, 오른쪽, 안에 넣을 것)]). 그림은 (이름, x, 높이, 선반 아래로 내려가는 만큼, 뒤집기)"""
import random
from PIL import Image
import pathlib
L=pathlib.Path(__file__).resolve().parent.parent/'look'
CR='#efe8da';AC=['#c9482c','#1d4f9c','#f3c65c','#1f6a6f','#dfc0a0']
def im(n,x,h,base,down=0,flip=0,cls=''):
    a,b=Image.open(L/(n+'.webp')).size;w=round(h*a/b);y=base-h+down;c=f' class="{cls}"' if cls else ''
    if flip: return f'<image{c} href="/look/{n}.webp" x="{-x-w}" y="{y}" width="{w}" height="{h}" transform="scale(-1 1)"/>'
    return f'<image{c} href="/look/{n}.webp" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def books(R,P,x0,x1,top,base,k):
    """x0에서 x1까지 책을 꽂는다. P는 색마다 모은 길. k는 책 굵기"""
    H=base-top;x=x0;dark=P.setdefault('#1b1815',[]);r=lambda c,a,b,w,h:P.setdefault(c,[]).append(f'M{a:.1f} {b:.1f}h{w:.1f}v{h:.1f}h-{w:.1f}z')
    while x<x1-3:
        w=min(R.choice((9,11,13,13,16,18,18,21,24,28,33))*k,x1-x)
        if x1-x-w<6: w=x1-x
        h=H*R.uniform(.62,.93);y=base-h;c=CR if R.random()<.87 else R.choice(AC);u=R.random();m=w-1.6
        r(c,x,y,m,h)
        if u<.1: r('#1b1815',x+2,y+2,m-4,h-4)
        elif u<.32:
            for t in (.07,.1,.86): r('#1b1815',x,y+h*t,m,1.8)
        elif u<.5 and w>12*k: r('#1b1815',x+m*.2,y+h*.14,m*.6,h*R.uniform(.12,.3))
        elif u<.62:
            for t in (.18,.72): r('#1b1815',x,y+h*t,m,h*.06)
        elif u<.72: r('#1b1815',x+m*.42,y+h*.2,max(1.6,m*.16),h*.45)
        x+=w
def shelf(cls,W,H,rows,k,seed,inside,board=7):
    R=random.Random(seed);bg=[];fr=[]
    for top,base,gaps in rows:
        P={};x=-4
        for a,b in gaps: books(R,P,x,a,top,base,k);x=b
        books(R,P,x,W+4,top,base,k)
        if '#1b1815' in P: P['#1b1815']=P.pop('#1b1815')
        bg+=[f'<path fill="{c}" d="{"".join(v)}"/>' for c,v in P.items()];bg.append(f'<path fill="{CR}" d="M0 {base}h{W}v{board}H0z"/>')
    return f'<svg class="{cls}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{"".join(bg)}{inside}</svg>'
def block(x,y,s,n,d):
    """두께 있는 글자. 옆면을 뒤에서부터 겹쳐 깔고 앞면을 얹는다. 오른쪽 위로 깊어진다"""
    return ''.join(f'<text class="tt sd" x="{x+i*d:.1f}" y="{y-i*d*.55:.1f}">{s}</text>' for i in range(n,0,-1))+f'<text class="tt fc" x="{x}" y="{y}">{s}</text>'
def tag(x,y,w,h):
    """고양이 머리 위, 윗선반에 매단 쪽지. 떨어뜨린 뒤에는 말이 바뀐다"""
    c=x+w/2;t=y+h*.66;k=h*.09
    return (f'<g class="tag"><path class="st" d="M{x+w*.055:.1f} {y-k*3.9:.1f}V{y+k*1.6:.1f}M{x+w*.945:.1f} {y-k*3.9:.1f}V{y+k*1.6:.1f}"/><path class="pp" d="M{x+k} {y}H{x+w-k}L{x+w} {y+k}V{y+h-k*.4}L{x+w-k*2} {y+h}H{x+k*.6}L{x} {y+h-k}V{y+k}z"/>'
        f'<circle cx="{x+w*.055:.1f}" cy="{y+k*1.6:.1f}" r="{k*.55:.1f}"/><circle cx="{x+w*.945:.1f}" cy="{y+k*1.6:.1f}" r="{k*.55:.1f}"/><text class="a" x="{c}" y="{t:.1f}" text-anchor="middle">쓰다듬어 주세요</text><text class="b" x="{c}" y="{t:.1f}" text-anchor="middle">다시 올려놓기</text></g>')
def hero():
    cat=lambda x,b,h,hp,hb,xp,xb:f'<g class="cat">{im("cat-guk",x,h,b+2,cls="p0")}{im("cat-push",xp,hp,b+2,cls="p1")}{im("cat-back",xb,hb,b+2,cls="p2")}</g>'
    # 제목은 가운데 줄 하나에, 양쪽 끝에는 책
    a=shelf('lg1',1600,930,[(-20,150,[(262,488),(1004,1252)]),(157,340,[(372,462),(806,1016),(1410,1538)]),(347,560,[(262,1338)]),(567,750,[(126,336),(616,1046),(1262,1412)]),(757,934,[(214,474),(986,1312)])],1,7,
        im('cat-walk',270,124,150,0,1)+im('man-lie',1010,112,150,2)+im('man-stand',382,168,340)+im('cat-press',812,80,340,0,1)+im('man-lean',132,178,750,0,1)+im('man-floor',1266,172,750)+im('cat-back',300,128,934,0,1)+im('man-nap',992,106,934,0,1)
        +block(284,534,'읽다 만 고',10,1.7)+cat(952,560,150,146,154,936,994)+im('man-sit',1416,262,340,134)
        +'<text class="ql" x="831" y="676" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="1180" y="526">어?</text><g class="jeon">'+block(1164,534,'전',10,1.7)+'</g>'+tag(938,356,216,46))
    b=shelf('sm1',390,576,[(-10,104,[(34,134),(222,384)]),(110,220,[(54,170),(270,320)]),(226,330,[(28,364)]),(336,446,[(88,318)]),(452,566,[(18,162),(234,332)])],.62,11,
        im('cat-walk',38,56,104,0,1)+im('man-lie',226,84,104,1)+im('man-lean',56,100,220,0,1)+im('man-stand',273,102,220)+im('cat-press',22,54,566,0,1)+im('man-floor',238,106,566)
        +block(33,316,'읽다 만 고',6,.9)+cat(237,330,57,50,66,236,252)
        +'<text class="ql" x="203" y="399" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="318" y="313">어?</text><g class="jeon">'+block(313,316,'전',6,.9)+'</g>'+tag(211,234,126,28),4)
    return a+b
def tower():
    """'오늘은 뭐가 걸려요?' 옆의 책 탑. 사다리로 올라온 사람이 튀어나온 책에 걸터앉고, 꼭대기 의자는 고양이가 차지했다"""
    R=random.Random(23);K='#1b1815';o=[];y=986
    hs=[50,44,48,44,46,38,46,44,42,44,48,44,40,42,46,42];cs=[0,CR,1,2,CR,3,CR,0,4,1,CR,3,2,CR,0,1]
    bx=lambda x,y,w,h,c,s='':o.append(f'<path fill="{c}"{s} d="M{x:.0f} {y:.0f}h{w:.0f}v{h:.0f}h-{w:.0f}z"/>');ol=f' stroke="{K}" stroke-width="2"'
    for i,(h,c) in enumerate(zip(hs,cs)):
        y-=h;w=R.randint(206,232);x=300-w/2+R.randint(-9,9);c=c if c==CR else AC[c]
        if i==8: x,w,Y=206,272,y
        bx(x,y,w,h-1,c,ol);d=K if c in(CR,AC[2],AC[4]) else CR;u=i%5
        if u==0: bx(x+18,y+1,5,h-3,d);bx(x+w-24,y+1,5,h-3,d)
        elif u==1: bx(x+w*.24,y+h*.3,w*.34,h*.36,d)
        elif u==2:
            bx(x+1,y+h*.24,w*.8,h*.5,'#fff',ol)
            for q in(.37,.49,.61): bx(x+1,y+h*q,w*.8,1,K)
        elif u==3: bx(x+14,y+1,14,h-3,d);bx(x+w*.45,y+h*.45,w*.3,3,d)
        else: bx(x+12,y+h*.2,3,h*.58,d);bx(x+w-16,y+h*.2,3,h*.58,d);bx(x+w*.3,y+h*.34,w*.4,h*.28,d)
    a,b,c,e,W=92,986,212,436,46;ln=lambda p,q,r,s:f'M{p:.0f} {q:.0f}L{r:.0f} {s:.0f}'
    g=ln(a,b,c,e)+ln(a+W,b+2,c+W,e+2)+''.join(ln(a+(c-a)*f,b+(e-b)*f,a+(c-a)*f+W,b+(e-b)*f+2) for f in (.06+.077*i for i in range(12)))
    o+=[f'<path fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" d="{g}"/>' for s,w in ((K,9.5),('#b98450',5.5))]
    o.append(im('chair',212,246,y)+im('cat-guk',261,76,y-62,0,1)+im('man-peel',318,318,Y,112))
    return f'<svg class="tw" viewBox="60 20 450 972" preserveAspectRatio="xMidYMin slice" role="img" aria-label="책을 쌓은 탑. 사다리로 반쯤 올라온 사람이 튀어나온 책에 걸터앉아 귤을 깐다. 꼭대기 의자는 고양이가 먼저 차지했다.">{"".join(o)}</svg>'
