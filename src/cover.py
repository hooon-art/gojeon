"""책장 표지 그림: python3 src/cover.py <창가 그림> <폴더 이름> [색]
색을 주면 그 색 한 가지로 칠한다(아직 제 그림이 없는 책). 결과는 shelf/<폴더 이름>.webp"""
import sys,pathlib
from PIL import Image,ImageOps
src,k,*c=sys.argv[1:];m=Image.open(src).convert('RGB');W,H=m.size
m=m.crop((int(W*.5),int(H*.13),int(W*.9),int(H*.8)))
if c:m=ImageOps.colorize(ImageOps.grayscale(m),c[0],'#fff6e4')
m.thumbnail((600,600));m.save(pathlib.Path(__file__).resolve().parent.parent/f'shelf/{k}.webp',quality=82)
