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
def hero():
    cat=lambda x,b,h,hp,hb,xp,xb:f'<g class="cat">{im("cat-guk",x,h,b+3,cls="p0")}{im("cat-push",xp,hp,b+2,cls="p1")}{im("cat-back",xb,hb,b+2,cls="p2")}</g>'
    a=shelf('lg1',1600,930,[(-20,122,[(262,462),(1010,1232)]),(129,366,[(88,292),(318,1000),(1318,1420)]),(373,610,[(500,1236)]),(617,800,[(118,318),(610,1052),(1272,1416)]),(807,940,[(204,452),(1002,1292)])],1,7,
        im('cat-walk',272,108,122)+im('man-lie',1016,104,122,2)+im('man-sit',110,316,366,166)+im('man-stand',1326,214,366)+im('man-lean',124,168,800)+im('man-floor',1276,166,800)+im('cat-press',212,88,940)+im('man-nap',1008,94,940)
        +'<text class="tt" x="326" y="346">읽다 만</text><text class="tt" x="512" y="590">고</text>'+cat(722,610,222,180,222,700,800)
        +'<text class="ql" x="831" y="728" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="1060" y="540">어?</text><g class="jeon"><text class="tt" x="1034" y="590">전</text></g>')
    b=shelf('sm1',390,716,[(-10,88,[(150,346)]),(93,222,[(14,372)]),(227,356,[(4,384)]),(361,470,[(40,164),(262,314)]),(475,584,[(88,318)]),(589,706,[(24,178),(262,360)])],.62,11,
        im('man-lie',154,84,88,1)+im('man-lean',42,104,470)+im('man-stand',266,104,470)+im('cat-press',30,58,706)+im('man-floor',266,104,706)
        +'<text class="tt" x="20" y="210">읽다 만</text><text class="tt" x="6" y="344">고</text>'+cat(112,356,106,84,108,106,142)
        +'<text class="ql" x="203" y="540" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="278" y="318">어?</text><g class="jeon"><text class="tt" x="262" y="344">전</text></g>',4)
    return a+b
