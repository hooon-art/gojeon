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
    cat=lambda x,b,h,hp,hb,xp,xb:f'<g class="cat">{im("cat-guk",x,h,b+2,cls="p0")}{im("cat-push",xp,hp,b+2,cls="p1")}{im("cat-back",xb,hb,b+2,cls="p2")}</g>'
    # 제목은 가운데 줄 하나에, 양쪽 끝에는 책
    a=shelf('lg1',1600,930,[(-20,150,[(262,488),(1004,1252)]),(157,340,[(372,462),(806,1016),(1410,1538)]),(347,560,[(262,1338)]),(567,750,[(126,336),(616,1046),(1262,1412)]),(757,934,[(214,474),(986,1312)])],1,7,
        im('cat-walk',270,124,150)+im('man-lie',1010,112,150,2)+im('man-stand',382,168,340)+im('cat-press',812,80,340)+im('man-lean',132,178,750)+im('man-floor',1266,172,750)+im('cat-back',300,128,934)+im('man-nap',992,106,934)
        +'<text class="tt" x="284" y="534">읽다 만 고</text>'+cat(946,560,164,146,168,936,990)+im('man-sit',1416,262,340,134)
        +'<text class="ql" x="831" y="676" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="1180" y="526">어?</text><g class="jeon"><text class="tt" x="1164" y="534">전</text></g>')
    b=shelf('sm1',390,576,[(-10,104,[(34,134),(222,384)]),(110,220,[(54,170),(270,320)]),(226,330,[(28,364)]),(336,446,[(88,318)]),(452,566,[(18,162),(234,332)])],.62,11,
        im('cat-walk',38,56,104)+im('man-lie',226,84,104,1)+im('man-lean',56,100,220)+im('man-stand',273,102,220)+im('cat-press',22,54,566)+im('man-floor',238,106,566)
        +'<text class="tt" x="33" y="316">읽다 만 고</text>'+cat(237,330,57,50,66,236,252)
        +'<text class="ql" x="203" y="399" text-anchor="middle">어디쯤에서 덮으셨나요?</text><text class="pen" x="318" y="313">어?</text><g class="jeon"><text class="tt" x="313" y="316">전</text></g>',4)
    return a+b
