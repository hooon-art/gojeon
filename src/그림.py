"""글 그림 만들기. 옛 책과 사진을 한 장에 모은 판(gojeon-sources-1.jpg)과 책 폴더의 사진에서 art/와 art/s/를 만든다.
쓰는 법: python3 src/그림.py <모은 판>. 그림을 더할 때만 돌린다. 출처는 src/자료.txt"""
import sys,pathlib
from PIL import Image,ImageOps,ImageChops
d=pathlib.Path(__file__).resolve().parent.parent;A=d/'art';(A/'s').mkdir(parents=True,exist_ok=True)
K='down beyond rope last-man night companions three-changes pigeons struggle selection eye bank descent gate equal earth center border cry tile tiger river elephant coin 01-geon 15-gyeom 47-gon 64-mije why64 who'.split()
def out(im,k,big=True,small=True):
    if big:im.save(A/f'{k}.webp',quality=80,method=6)
    if small:im.resize((720,480),Image.LANCZOS).save(A/f's/{k}.webp',quality=80,method=6)
S=Image.open(sys.argv[1]).convert('RGB')
for i,k in enumerate(K):
    im=S.crop((i%5*1500,i//5*1000,i%5*1500+1500,i//5*1000+1000))
    if k in('eye','pigeons','coin'):im=ImageChops.multiply(im,Image.new('RGB',im.size,'#f1ebdd'))  # 흰 종이는 따뜻한 빛으로
    out(im,k)
# 격몽요결: 이이의 글씨. 목록은 종이 빛, 글 위 큰 그림은 먹 바탕
TX=dict(start=.5,habits=.47,posture=.8,reading=.44,parents=.44,mourning=.5,rites=.55,home=.44,others=.3,world=.62)
for k,t in TX.items():
    im=Image.open(d/f'gyeokmong/{"ipji" if k=="start" else k}.webp').convert('L');w=int(im.width*.6);h=int(w/1.5);x=max(6,min(im.width-w-8,int(im.width*t-w/2)));y=int(im.height*.1)
    c=im.crop((x,y,x+w,y+h)).resize((1500,1000),Image.LANCZOS)
    out(ImageOps.colorize(c,'#1d1915','#ebe3d1'),k,big=False);w=im.width-16;h=int(w/1.5);y=int(im.height*.05)
    c=im.crop((8,y,8+w,y+h)).resize((1500,1000),Image.LANCZOS);out(ImageOps.colorize(ImageOps.invert(c),'#1b1713','#d9cfba'),k,small=False)
o=Image.open(d/'gyeokmong/ojukheon.webp').convert('RGB');out(ImageOps.fit(o,(1500,1000),Image.LANCZOS),'start',big=False);out(ImageOps.fit(o,(1500,1000),Image.LANCZOS),'reading',small=False)
