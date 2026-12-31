"""책장 표지 그림: python3 src/cover.py <창가 그림> <폴더 이름> [색]
한옥 마루 그림은 python3 src/cover.py <그림> <폴더 이름> --maru (고양이가 낮게 있어 아래쪽을 자른다)
색을 주면 그 색 한 가지로 칠한다(아직 제 그림이 없는 책). 결과는 shelf/<폴더 이름>.webp"""
import sys,pathlib
from PIL import Image,ImageOps
src,k,*c=sys.argv[1:];maru='--maru' in c;c=[x for x in c if x!='--maru'];m=Image.open(src).convert('RGB');W,H=m.size
x,y,X,Y=(.444,.252,.894,.998) if maru else (.5,.13,.9,.8)
m=m.crop((int(W*x),int(H*y),int(W*X),int(H*Y)))
if c:m=ImageOps.colorize(ImageOps.grayscale(m),c[0],'#fff6e4')
m.thumbnail((600,600));m.save(pathlib.Path(__file__).resolve().parent.parent/f'shelf/{k}.webp',quality=82)
# 첫 화면 책장 그림(가로)
import sys;from PIL import Image as _I
_m=_I.open(sys.argv[1]).convert('RGB');_w,_h=_m.size;_m.crop((int(_w-_h*1.44),int(_h*.02),_w,int(_h*.98))).resize((1000,667),_I.LANCZOS).save(f'shelf/{sys.argv[2]}-w.webp',quality=82,method=6)
