"""Maps for the older Run50 articles, in the Missouri look: real medal on a ribbon, state + city in the
map's thin hand lettering, one arrow style per race. Usage: python tools/build_old_run50_maps.py [key ...]"""
import sys,threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
import build_medal_maps as m
from fill_alaska_gap import fill
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/run50-medal-maps-20261230'
LOU='M1500 660 C1350 555 1040 760 ${x-6} ${y+26}'
LOU2='M1499 655 C1410 612 1290 634 1112 652 C1084 654 1084 600 ${x-26} ${y+18}' # goes round the TN letters
# key: state, states coloured so far, star city, caption, arrow, arrow ink, ribbon, ribbon edge, route
MAPS={
'ky-louisville':('KY',1,'Louisville','肯塔基 路易斯维尔','trail','#1f4fa0','#3a46a8','#ffffff',LOU),
'ky-derby21':('KY',1,'Louisville','肯塔基 路易斯维尔','stripe','#23315f','#1f6fb5','#f08a24',LOU2),
'ky-derby23':('KY',7,'Louisville','肯塔基 路易斯维尔','dots','#1667b0','#8d97a5','#2f7fd0',LOU2),
'ky-derby24':('KY',18,'Louisville','肯塔基 路易斯维尔','wave','#b3202e','#c0212f','#ffffff',LOU2),
'ky-hatfield':('KY',20,'Williamson','肯塔基 威廉姆森','dashdot','#2b2f8f','#17191d','#f0c419','M1512 575 C1400 572 1340 578 ${x+24} ${y+8}'),
'ky-louisville24':('KY',22,'Louisville','肯塔基 路易斯维尔','kernel','#a8741a','#17191d','#d9962e',LOU2),
'ky-derby25':('KY',24,'Louisville','肯塔基 路易斯维尔','plank','#1f5fae','#1f5fae','#f0824a',LOU2),
'oh-cleveland':('OH',2,'Cleveland','俄亥俄 克利夫兰','strings','#2a4aa5','#eceaf0','#7a7f95','M1512 575 C1330 620 1345 500 ${x+22} ${y+18}'),
'oh-cincinnati':('OH',7,'Cincinnati','俄亥俄 辛辛那提','bounce','#c2557a','#2f63b5','#ffffff','M1512 568 C1400 580 1310 548 ${x+22} ${y+10}'),
'ny':('NY',3,'New York City','纽约州 纽约市','rail','#e07a12','#24479f','#ffffff','M1650 512 C1690 440 1620 424 ${x+78} ${y+2}'),
'ca':('CA',4,'San Francisco','加州 旧金山','wind','#c43d1c','#1f4bb0','#ffffff','M1490 759 C1000 728 360 772 ${x+10} ${y+28}'),
'in':('IN',5,'Indianapolis','印第安纳 印第安纳波利斯','stripe','#1c3f94','#1c3f94','#ffffff','M1512 575 C1300 600 1150 655 ${x+12} ${y+30}'),
'hi':('HI',6,'Honolulu','夏威夷 火奴鲁鲁','wave','#0a7f9c','#d8a740','#ffffff','M1490 800 C1200 850 900 900 ${x+30} ${y-10}'),
'ga':('GA',7,'Atlanta','佐治亚 亚特兰大','diamond','#1f7a4c','#1f7a4c','#c9e265','M1490 740 C1400 760 1220 790 ${x-2} ${y+26}'),
'co':('CO',8,'Denver','科罗拉多 丹佛','zigzag','#6a3c96','#2a5fb8','#ffffff','M1500 600 C1230 690 880 630 ${x+14} ${y+26}'),
'ak':('AK',9,'Anchorage','阿拉斯加 安克雷奇','trail','#d9571a','#d2462c','#ffffff','M1490 800 C1150 880 700 850 ${x+24} ${y-10}'),
'fl-disney':('FL',15,'Orlando','佛罗里达 奥兰多','bounce','#5a3fb5','#4b3fa8','#9fd04a','M1490 790 C1440 790 1410 805 ${x+24} ${y-6}'),
'fl-miami':('FL',15,'Miami','佛罗里达 迈阿密','dots','#e2611c','#17305a','#f0702a','M1486 850 C1460 890 1440 912 ${x+24} ${y+0}'),
'nc':('NC',16,'Oak Island','北卡 橡树岛','wave','#1a7f86','#1f5c3c','#f0c04a','M1492 700 C1475 676 1455 664 ${x+24} ${y+6}'),
'ar':('AR',17,'Little Rock','阿肯色 小石城','plank','#3b7f2a','#f0862a','#3aa0a0','M1500 640 C1350 605 1180 668 ${x+24} ${y+2}'),
'sc':('SC',18,'Greer','南卡 格里尔','rope','#27419a','#2b46b0','#f2c03a','M1500 630 C1440 625 1370 625 ${x+24} ${y-4}'),
'pa':('PA',19,'Pittsburgh','宾州 匹兹堡','rail','#2f3a48','#16181c','#f0b51f','M1512 575 C1330 620 1362 502 ${x+18} ${y+25}'),
'wi':('WI',20,'Green Bay','威斯康辛 绿湾','strings','#1c5fb8','#7fb2e8','#ffffff','M1512 560 C1300 600 1130 640 ${x+12} ${y+28}'),
'mi':('MI',21,'Grand Rapids','密歇根 大急流城','diamond','#9a6b1c','#2b4c9c','#d9b36a','M1512 560 C1300 600 1070 620 ${x-16} ${y+26}'),
'nh':('NH',22,'Keene','新罕布什尔 基恩','kernel','#c2541a','#e0632a','#ffffff','M1680 500 C1740 360 1660 255 ${x+28} ${y-20}'),
'la':('LA',23,'Baton Rouge','路易斯安那 巴吞鲁日','rope','#4b2f8a','#24406e','#b9d532','M1490 780 C1350 860 1200 870 ${x+24} ${y+10}'),
'va':('VA',24,'Roanoke','弗吉尼亚 罗阿诺克','wind','#c0431c','#2196dd','#17305a','M1512 549 C1450 551 1400 555 ${x+24} ${y+6}'),
'nd':('ND',25,'Fargo','北达科他 法戈','dashdot','#9a7a12','#1f4f8f','#e4c94a','M1700 505 C1720 60 1150 60 ${x+20} ${y-26}'),
'ks':('KS',26,'El Dorado','堪萨斯 埃尔多拉多','road','#b0301c','#c2281c','#f0b51f','M1505 552 C1360 568 1160 613 ${x+26} ${y+10}'),
'vt':('VT',27,'Warren','佛蒙特 疯河谷','zigzag','#a3232f','#24408e','#ffffff','M1680 500 C1740 380 1640 262 ${x+26} ${y+2}'),
'al':('AL',28,'Huntsville','阿拉巴马 亨茨维尔','trail','#c0262f','#cf2c2f','#ffffff','M1500 630 C1350 598 1260 650 ${x+24} ${y+0}'),
'az':('AZ',29,'Buckeye','亚利桑那 巴克艾','dots','#c8641a','#e39a1c','#ffffff','M1490 757 C1100 730 700 750 ${x+24} ${y+10}'),
}
m.LABEL.update({k:(x,y,'') for k,x,y in [('KY',1227,588),('IN',1174,460),('OH',1256,493),('NY',1426,366),('CA',355,580),('GA',1278,731),('CO',680,540),('AK',260,888),('FL',1353,891),('NC',1370,618),('AR',1032,722),('SC',1335,677),('PA',1379,453),('WI',1070,370),('MI',1210,412),('LA',1033,796),('VA',1398,542),('ND',843,275),('KS',866,566),('AL',1187,731),('AZ',548,655)]})
for k,(code,n,city,cap,style,ink,rib,edge,path) in MAPS.items():
    m.STATES['run50-medals/'+k]=(None,code,n,city,'','',ink,path);m.LOOK['run50-medals/'+k]=(style,tuple(cap.split()),m.INK,rib,edge)
lock=threading.Lock();html=m.maps.build_html
def build_html(cfg): # Cincinnati is a bonus race: its dot belongs to its own map only
    with lock:
        extra=[('OH','Cincinnati',39.1031,-84.5120)]*(MAPS_CITY(cfg)=='Cincinnati');m.maps.CITY_DOTS.extend(extra);dots=list(m.maps.CITY_DOTS)
        if EARLY(cfg):m.maps.CITY_DOTS[:]=[x for x in dots if x[1]!='Williamson'] # the second Kentucky town came after state 20
        try:return html(cfg)
        finally:
            m.maps.CITY_DOTS[:]=dots
            if extra:m.maps.CITY_DOTS.pop()
def MAPS_CITY(cfg):return getattr(cfg,'city',None) or list(vars(cfg).values())[3]
def EARLY(cfg):return next((v for v in vars(cfg).values() if isinstance(v,int) and not isinstance(v,bool)),99)<20
m.maps.build_html=build_html
def main(k):
    im=m.render('run50-medals/'+k);im=im.resize((1764,round(1764*im.height/im.width)),Image.LANCZOS)
    a=np.asarray(im).astype(int).copy();h,w=a.shape[:2];yy,xx=np.mgrid[:h,:w];near=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))<34
    a[near&(a[...,0]>174)&(a.min(2)>165)]=(170,217,243) # white slivers from the map's rounded corners
    if k=='nc': # the base map's own NC label shines through beside ours
        q=a[520:580,1300:1410];g=np.array([156,196,55]) if False else np.median(q[q.sum(2)>330],axis=0);q[abs(q-g).max(2)<48]=g
    OUT.mkdir(parents=True,exist_ok=True);p=OUT/f'{k}.jpg';Image.fromarray(a.astype('uint8')).save(p,quality=93,subsampling=0);fill(p);return k,p.stat().st_size//1024
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(main,sys.argv[1:] or MAPS):print(*r)
