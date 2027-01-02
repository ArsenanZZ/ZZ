"""Chapter-heading pictures whose runner wears what he wore in that chapter, in step with the opening GIF.

LOOK[key] = (upload folder, five plate colours, five moments of the opening GIF or outfit names). Usage: draw_chapter_runners.py <key> [<key> ...]
"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).parent));import draw_runner_story as story
W,H=1200,310
LOOK={
 'al':('阿拉巴马',((40,128,96),(150,62,44),(214,48,92),(70,86,150),(0,140,160)),('sat','sat','coat','sweater','jersey')),
 'ac':('大西洋城',((24,132,82),(196,48,146),(238,128,24),(28,104,198),(14,156,156)),(5,5,5,50,80)),
 'ba':('巴尔的摩',((214,62,48),(36,86,178),(92,164,34),(142,72,190),(226,158,10)),(5,5,5,34,80)),
 'il':('芝加哥',((0,126,148),(206,32,48),(34,72,160),(196,132,0),(214,60,130)),(5,5,50,60,80)),
 'ct':('康涅狄格',((0,146,142),(140,28,58),(48,62,150),(236,164,12),(222,92,150)),(5,5,5,60,80)),
 'de':('',((236,122,30),(226,84,132),(36,104,214),(74,134,56),(204,42,44)),(5,5,5,60,80)),
 'co':('科罗拉多',((188,92,48),(98,60,150),(208,38,40),(30,92,190),(222,62,128)),(5,5,5,60,80)),
 'fl':('佛罗里达',((0,148,186),(20,132,78),(40,84,196),(234,100,34),(224,160,8)),('trip','d1','d2','d3','d4')),
 'pa':('匹兹堡',((180,130,0),(70,96,140),(40,44,58),(92,140,40),(196,64,44)),('coat','coat','race','orange','race')),
 'wi':('绿湾',((216,148,10),(150,48,96),(40,54,120),(20,140,150),(28,110,70)),('coat','coat','cap','cap','race')),
 'mw':('大急流城',((62,130,200),(236,70,112),(70,64,130),(238,104,24),(92,138,44)),('park','aloha','night','race','race')),
 'nh':('基恩',((214,160,0),(232,104,28),(214,44,66),(40,92,190),(44,120,84)),('rain','tee','red','race','race')),
 'yua':('远安',((74,98,140),(196,52,60),(222,160,0),(40,138,84),(232,96,32)),('trip','trip','trip','race','race')),
 'cz':('长治',((206,48,58),(226,122,16),(18,124,106),(92,140,10),(150,92,46)),('trip','trip','trip','warm','dark')),
 'wx':('无锡',((44,84,190),(238,112,52),(122,84,184),(222,62,128),(44,150,70)),('day','rabbit','day','race','race')),
 'xm':('厦门',((34,84,170),(20,140,124),(122,84,184),(236,118,24),(210,40,56)),('day','day','coat','race','race')),
 'h17':('哈尔滨2017',((40,126,80),(150,60,120),(24,110,190),(226,104,24),(206,40,44)),('day','day','race','race','race')),
 'hy':('合肥',((32,112,188),(206,40,44),(74,152,40),(226,120,20),(20,132,140)),('day','day','race','race','whu')),
 'ee':('鄂尔多斯',((28,92,170),(150,60,170),(238,120,24),(206,40,62),(196,132,30)),('trip','trip','race','night','sand')),
 'wuh':('武汉',((214,158,0),(200,46,56),(34,90,206),(20,136,160),(232,98,40)),('trip','trip','race','race','hike')),
 'gan':('广安',((60,104,170),(38,42,56),(204,38,48),(222,140,20),(46,130,90)),('trip','trip','race','race','trip')),
 'yic':('宜昌',((30,136,124),(232,104,44),(70,84,168),(214,48,50),(52,140,70)),('trip','trip','race','race','trip')),
 'csh':('长沙',((92,86,170),(200,120,20),(36,112,170),(232,104,32),(190,48,70)),('trip','trip','visor','race','hood')),
 'hk':('香港',((212,44,58),(240,134,36),(40,66,150),(132,96,200),(48,154,214)),('trip','trip','clear','race','race')),
 'gl':('桂林',((112,72,176),(224,104,92),(226,164,16),(38,132,84),(20,150,160)),('night','dawn','race','race','race')),
 'xy':('襄阳',((222,92,40),(36,96,196),(40,140,88),(206,40,52),(202,142,10)),('wed','blue','blue','race','late')),
 'hb':('哈尔滨',((30,130,210),(214,120,20),(110,70,200),(190,40,46),(18,140,140)),('teal','blue','race','late','home')),
 'xn':('西宁',((228,150,10),(230,92,40),(20,130,120),(40,120,210),(176,28,48)),('teal','yellow','black','hat','late')),
 'ls':('拉萨',((20,140,200),(90,140,40),(150,40,52),(60,70,170),(238,130,20)),('blue','blue','blue','night','race')),
 'cx':('楚雄',((232,120,24),(30,130,86),(150,56,160),(30,92,200),(206,44,36)),('night','green','grad','sleeve','late')),
 'lps':('六盘水',((24,128,140),(70,140,50),(40,70,170),(236,110,30),(206,44,60)),('city','hill','sleeve','race','late')),
 'la':('路易斯安那',((20,150,128),(112,66,170),(226,112,30),(206,150,10),(30,96,190)),('tee','tee','grey','race','late')),
 'va':('弗吉尼亚',((206,62,54),(224,140,20),(34,110,210),(112,80,176),(40,140,92)),('trip','coat','race','race','race')),
 'nd':('北达科他',((40,140,92),(222,84,150),(214,146,14),(24,128,206),(206,62,54)),('camp','start','start','race','race')),
 'ks':('堪萨斯',((206,62,48),(28,104,206),(206,146,18),(40,136,84),(236,98,26)),('trip','start','race','race','after')),
 'vt':('佛蒙特',((40,140,92),(28,150,206),(214,52,58),(206,150,20),(96,90,210)),('trip','race','race','race','after')),
 'kyh':('哈特菲尔德',((176,104,40),(36,98,206),(128,72,186),(30,142,86),(212,54,58)),('trip','race','race','race','after')),
 'kyd21':('德比2021',((206,150,20),(56,84,170),(24,140,160),(212,72,58),(128,72,186)),('coat','coat','race','camo','coat')),
 'kyd23':('德比2023',((28,140,128),(232,124,30),(40,60,130),(44,150,210),(222,62,104)),('suit','clear','race','race','race')),
 'kyd24':('德比2024',((224,140,20),(30,126,196),(38,138,96),(216,58,54),(214,84,150)),('plain','race','race','race','oaks')),
 'kyd25':('德比2025',((92,76,178),(238,106,28),(202,40,52),(40,136,84),(226,78,140)),('fri','start','mid','mid','race')),
 'kyl24':('路易2024',((196,120,24),(36,104,170),(112,76,160),(204,40,50),(30,132,88)),('coat','clear','race','race','gown')),
 'oh23':('辛辛那提',((226,92,136),(70,84,170),(34,140,112),(224,92,28),(190,136,20)),('fri','clear','clear','clear','race')),
 'sc':('南卡',((34,62,150),(122,142,40),(28,142,84),(228,110,24),(150,92,40)),('coat','coat','race','purple','race')),
 'ar':('小石城',((88,148,40),(208,80,140),(70,74,160),(206,74,30),(20,134,160)),('coat','coat','race','race','tee')),
 'nc':('北卡',((222,146,30),(118,88,178),(20,140,152),(192,46,52),(30,118,70)),('coat','front','front','back','back')),
 'mi':('迈阿密',((232,76,136),(200,40,46),(98,74,164),(242,112,28),(26,90,196)),('tee','tee','night','race','race')),
 'hi':('夏威夷',((236,98,78),(0,140,160),(70,150,70),(122,70,170),(200,146,20)),(5,5,5,5,80)),
 'in':('印第安纳',((58,96,170),(224,148,0),(214,58,130),(120,64,168),(94,146,40)),(5,5,5,5,5)),
 'mn':('明尼苏达',((216,78,120),(36,104,184),(44,140,82),(150,88,50),(232,116,32)),(5,5,5,60,80)),
 'ms':('密西西比',((206,52,58),(30,104,196),(226,152,20),(122,76,178),(40,150,84)),(5,5,5,32,80)),
 'tn':('田纳西',((112,64,176),(226,106,28),(226,74,140),(204,144,12),(32,84,190)),(5,5,5,60,80)),
 'om':('奥马哈',((222,84,122),(234,166,14),(106,84,178),(70,146,62),(20,102,196)),(5,5,5,5,80)),
 'tx':('德克萨斯',((196,56,140),(206,36,44),(20,156,180),(112,124,48),(236,132,24)),(5,5,60,60,80)),
 'wv':('西弗吉尼亚',((58,112,176),(20,132,74),(232,124,36),(204,36,60),(150,80,42)),(5,5,5,5,80)),
}
def plate(t,rgb):
    w,ph,h=176,196,270;m=Image.new('RGBA',(w,h),rgb+(0,));d=ImageDraw.Draw(m)
    for x in(46,w-46):d.rectangle((x-4,ph-6,x+3,h),fill=rgb+(255,))
    d.rounded_rectangle((0,0,w-1,ph-1),10,fill=rgb+(255,));z=400
    while True:
        f=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',z);b=f.getbbox(t)
        if b[2]-b[0]<=124 and b[3]-b[1]<=140:break
        z-=2
    d.text((w/2-(b[2]+b[0])/2,ph/2-(b[3]+b[1])/2),t,font=f,fill='white');return m
def dressed(key,sets,t,i):
    """The runner of step i, wearing what he had on at frame t of the opening GIF."""
    o=story.RACES[key][3];A,B,_=sets
    if 'days' in o:return A[t][i]
    if 'outfits' in o:
        im=A[t][i];return story.worn(im,i,o,o['lens'][0],None,None,False) if t=='coat' else im
    im=(B if 'ball' in o and t>=o['ball'] else A)[i];L=o.get('lens');bn=o.get('band');j=o.get('jacket') if t<o.get('off',999) else None
    return story.worn(im,i,o,L and story.mix(L[0],L[1],story.ramp(t,L[2]-4,L[2]+6)),j,o.get('cap') if t<o.get('capoff',999) else None,bool(j and j[2]),o.get('visor') if t<o.get('visoroff',999) else None,bn and t<bn[1] and bn[0])
def main(key):
    name,tones,when=LOOK[key];O=story.R/'assets'/story.RACES[key][0];O.mkdir(exist_ok=True);D=story.R.parent/('素白版-上传图片'+('-'+name if name else ''));D.mkdir(exist_ok=True);sets=story.base(key);y=H-14;rh=236
    for n in range(5):
        f=O/f'chapter-{n+1}.png';rgb=tones[n]
        i=4 if n%2 else 10;a=dressed(key,sets,when[n],i);a=story.edge(a);a=a.crop(a.getbbox());a=a.resize((round(a.width*rh/a.height),rh),Image.LANCZOS);back=n==4
        if back:a=a.transpose(Image.FLIP_LEFT_RIGHT)
        sg=plate(str(n+1),rgb);gap=44;x=[0,250,480,W-a.width-gap-sg.width,470][n];sx=x-gap-sg.width if back else x+a.width+gap
        im=Image.new('RGBA',(W,H),rgb+(0,));d=ImageDraw.Draw(im);done=(x+a.width//2,W) if back else (0,x+a.width//2)
        for q in range(0,W,40):d.rectangle((q,y,q+18,y+3),fill=rgb+(150,))
        d.rectangle((done[0],y-1,done[1],y+4),fill=rgb+(255,));im.alpha_composite(a,(x,y-rh+6));im.alpha_composite(sg,(sx,y-sg.height+4))
        im.quantize(200,method=Image.Quantize.FASTOCTREE).save(f,optimize=True);(D/f'{n+2}-标题序号0{n+1}.png').write_bytes(f.read_bytes())
    print(key,flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:main(k)
