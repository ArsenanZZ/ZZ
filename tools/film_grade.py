"""film.py <in.webp> <out.webp> <mode> [strength]  电影版（第3版手册）：只加强原片已有的明暗和冷暖，不添光。
mode: night 黑金夜景 / rain 雨晨冷暖 / water 水面亮光 / cloud 云隙光"""
import sys,numpy as np
from PIL import Image,ImageFilter
M={'night':(.30,(-.010,.000,.020),(.05,.018,-.05),.35,1.12),'rain':(.20,(-.022,-.002,.026),(.022,.008,-.022),.25,1.06),'water':(.16,(-.022,.002,.022),(.05,.020,-.045),.15,1.06),'cloud':(.16,(-.014,.000,.018),(.045,.018,-.040),.10,1.10)}
def film(im,mode,s=1.):
    dark,cool,warm,mute,sat=M[mode];a=np.asarray(im.convert('RGB')).astype('f4')/255
    L=a@np.array([.299,.587,.114],'f4');B=np.asarray(Image.fromarray((L*255).astype('u1')).filter(ImageFilter.GaussianBlur(im.width/60))).astype('f4')/255
    sh=np.clip(1-B/.55,0,1)[...,None];hi=np.clip((L-.45)/.45,0,1)[...,None]
    C=a-L[...,None];w=(a[...,0]-a[...,2])[...,None];isw=np.clip(w/.15,0,1)
    o=L[...,None]+C*((1-mute*s*(1-isw))+(sat-1)*s*isw)            # mute non-warm stray colours, keep the warm ones
    o=o*(1-dark*s*sh*(1-.6*hi))                                     # settle shadows, lights stay
    o=o+s*np.array(cool,'f4')*(1-hi)*(1-.8*isw)
    o=o+s*np.array(warm,'f4')*hi*(.35+.65*isw)*(1-np.clip((L[...,None]-.93)/.07,0,1))
    return Image.fromarray((np.clip(o,0,1)*255+.5).astype('u1'))
if __name__=='__main__':film(Image.open(sys.argv[1]),sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else 1).save(sys.argv[2],quality=90,method=4)
