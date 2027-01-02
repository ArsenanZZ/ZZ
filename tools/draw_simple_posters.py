"""Simple three-colour in-article posters: big state name, one hero, three panels.

The layout never changes; each state gets its own colours and surface.
  san-antonio    terracotta like dry adobe: the Alamo under a full moon
  west-virginia  layers of cut green paper: one country road through the hills
  chicago        lake blue in coarse print dots: the Bean under the Hancock tower, four red stars
  st-joseph      mustard kraft envelope with a postmark: the Pony Express rider under a pale sun
  anchorage      ice white with frost: a black bear under a snow peak, orange sun
  denver         dusty pink sandstone: seats between the slabs of Red Rocks
  cleveland      steel grey, brushed like metal: an orange guitar standing up out of the lakefront skyline
  delaware       dusk purple with plank grain: the boardwalk bending through the marsh
  connecticut    cream leather: Harkness Tower, a basketball sun, the ducks by the greenway
  massachusetts  cobalt rag paper: the first volleyball over a Holyoke mill
  minnesota      northern night: a wolf at the moon under green lights
  rhode-island   sea blue sailcloth: one leaning sailboat
  atlantic-city  card-table green: the pier wheel and Lucy the elephant
  louisville     bourbon-orange oak: a thoroughbred at the white plank fence
  new-york       black night in a grid of lamps: the Statue of Liberty before a taxi-yellow moon
  san-francisco  fog aqua: an orange Golden Gate tower above rolling fog
  indianapolis   autumn gold: the Monument Circle column, statehouse dome and a chequered line
  honolulu       sunset coral: the rainbow over Diamond Head, sea and a palm
  atlanta        soft peach-leaf green: the skyline from the bridge, a peach for the sun
  buckeye        desert dusk pink with sand ripples: a giant saguaro, a low sun and a skydiver over the runway
  tulsa          Route 66 sign red on asphalt grit: the Golden Driller with a hand on his derrick
  omaha          corn yellow on dry husk: one ear of corn over striped fields
  maine          birch-bark white: a white pine bough over a winding river
  nashville      night indigo with record grooves: a guitar-pick sun over the footbridge
  huntsville     olive rocket-plate metal with seams and rivets: the Saturn V before a red sun, smoke like cotton
  orlando        lavender with orange-peel dimples: a storybook castle before a sliced orange, rockets going up
  oak-island     shell pink, wet-in-wet salt blooms: the green octopus of the medal holding the three-band lighthouse
  pittsburgh     steel charcoal, brushed scratches: the yellow bridge between stone towers, a pickle running over it, the red incline
  green-bay      grass green, mown stripes: a cow with the cheese hat holding a football inside the stadium
  grand-rapids   maroon before dawn, ember sparks: a runner rising from the alchemy furnace, the blue bridge behind
  keene          slate blue, dry leaf veins: a man in a red cape with his fist up, maples, the white church, headstones
  yuanan         grey-blue sky, silk threads: green ridges, a gold rapeseed field, one pale road; flat silhouettes, no outlines, no runners
  wuhan17        slate blue, wet steel: the Yellow Crane Tower in flat gold over the truss bridge in rain; flat silhouettes, no outlines, no runners
  hefei17        ochre, folded tissue paper, flat shapes without outlines: a red sun with a crayfish cut out of it, a low row of white Huizhou houses and dark Chaohu lake; no runners
  ordos17        indigo to orange bands, wind ripples of sand: a thin moon and one camel train, from daylight into the dark; flat silhouettes, no outlines, no runners
  changzhi17     burnt orange, sun-baked clay: the Shangdang gate in front of a big sun, the long climb; flat silhouettes, no outlines, no runners
  guangan        crimson wood: a black cat and a white cat from behind on a roof ridge; flat silhouettes, no outlines, no runners
  yichang        pale green to deep teal: cliffs of the gorge one behind another, one red sail; flat silhouettes, no outlines, no runners
  changsha       oat and teal: an orange for a sun behind Orange Island; flat silhouettes, no outlines, no runners
  hongkong       neon pink, subway mosaic tiles: a red-sailed junk crossing Victoria Harbour, a big yellow moon, skyline and wheel; no runners
  guilin         tomato red, split-bamboo strips: Elephant Trunk Hill drinking from the river, a pagoda on its back, an egg-yolk sun and a raft; no runners
  xiangyang      jade green, old city-wall brick: a swordsman in a wide hat and red cape on his box, the gate tower; no runners
  wuhan18        race-shirt yellow and royal blue, knitted sports cloth: the Chu City gate over East Lake before a red sun, three kayaks on the water; flat silhouettes, no outlines, no runners
  xian           plum night, laid wall bricks: the Big Wild Goose Pagoda in gold before a big moon, the city wall and a row of red lanterns; flat silhouettes, no outlines, no runners
  lanzhou        loess sand, wind-laid dust: one big Yellow River water wheel before a pale sun, the old iron bridge and the white pagoda; flat silhouettes, no outlines, no runners
  wuxi           pale jade, loose silk weave: an old three-sailed Taihu boat and the arched bridge of Turtle Head Isle under pink cherry boughs; flat silhouettes, no outlines, no runners
  xiamen         storm blue, rippled sea silk: the twin sail towers in rain over the strait, the swallow-tail roofs of the university in coral in front; flat silhouettes, no outlines, no runners
  harbin17       dusk pink, wet paving: Saint Sophia Cathedral in one dark green shape on a pale sun, given back by the wet square; flat silhouettes, no outlines, no runners
  harbin26       lilac river ice: snowflake wheel, opera house, old iron bridge, a red sausage and a mug of kvass
  xining         jade-green salt print: a yak on the shore of Qinghai Lake, a low red sun
  lhasa          dusk-blue limewash: the Potala in front of a big gold sun
  chuxiong       flame red cross-stitch: the golden bird before a ten-rayed sun, a green and white caterpillar in a visor
  liupanshui     deep teal batik with wax cracks: the Beipanjiang bridge tower in the clouds over karst peaks, a horse, a torch
  baton-rouge    LSU purple, still swamp water: a tiger holding up a beer can, bald cypresses with moss, a white car on the highway over the water
  roanoke        dawn orange, trail-map contour lines: blue ridges, the Roanoke Star on its scaffold, a winding road, a goat in a flowered shirt and yellow sunglasses
  fargo          hazy pink, soft flannel bands: wind turbines on flat land, the Fargo theatre sign, a cross-looking ear of corn waving
  el-dorado      tornado-sky mint, loose gravel: a twister carrying off a farmhouse and red shoes, a huge sunflower, a turtle by the straight white road
  mad-river      pear green, patchwork quilt with stitches: a red covered bridge over the river, the medal rooster, a watermelon rising behind the mountains
  hatfield       misty periwinkle, feed-sack weave: a pink pig on the swinging bridge, a bearded man of each family on either bank
  derby21        lemon yellow, rain rings: a bay horse in the zigzag club vest, visor and dark glasses, red arch bridge and Louisville in the rain
  derby23        turf green, hoofprints: Churchill Downs with a giant pink Derby hat hung on one of the twin spires, runners on the infield
  derby24        turquoise, slanted ripstop cloth: a hot-air balloon that is the red rose of the medal, a cream car chasing it past Louisville
  derby25        bright orange, cake crumb texture: a two-tier cake with fifty in candles, runners crossing the Big Four Bridge at sunset
  louisville24   wheat tan, parchment texture: the red mile 26 sign wearing a doctoral tam, a tall railway bridge at first light and red berries
  cincinnati     storm indigo, rain on a window: a golden winged pig in goggles and snorkel leaping over the blue Roebling bridge
  greer          butter yellow, warm asphalt grit: a mule sitting down on the lap road, the bearded man pulling
  little-rock    magnolia pink, chipped stone facets: the T. rex of the medal looking down at the white State Capitol
  miami          mint terrazzo with chips: a flamingo before the sun of the medal, an Art Deco hotel
Usage: draw_simple_posters.py <state> out.png     Homepage covers stay separate files.
"""
import re
import io,math,sys
import cv2,numpy as np,resvg_py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,Q=1600,1000,2
CN,EN='C:/Windows/Fonts/NotoSerifSC-VF.ttf','C:/Windows/Fonts/impact.ttf'
h=lambda c:'#%02x%02x%02x'%c
P=lambda *p:'M'+' L'.join('%.1f %.1f'%tuple(q) for q in p)+'Z'
rect=lambda x0,y0,x1,y1:P((x0,y0),(x1,y0),(x1,y1),(x0,y1))
arch=lambda x,w,top,bot:f'M{x-w} {bot} L{x-w} {top} A{w} {w} 0 0 1 {x+w} {top} L{x+w} {bot}Z'
path=lambda d,f,x='':f'<path d="{d}" fill="{f}" {x}/>'
state,out=sys.argv[1:3];rnd=np.random.default_rng({"san-antonio":14,"miami":1528,"oak-island":1616,"little-rock":1717,"greer":1818,"cincinnati":1104,"xiangyang":2424,"guilin":2525,"hongkong":2626,"yuanan":101,"wuhan17":202,"changzhi17":404,"ordos17":505,"hefei17":303,"harbin17":606,"harbin18":303,"xiamen":1010,"wuxi":1111,"wuhan18":1212,"guangan":707,"yichang":808,"changsha":909,"louisville24":1103,"derby25":2505,"derby24":2404,"derby23":2303,"derby21":2101,"hatfield":101,"mad-river":2727,"el-dorado":2626,"fargo":2525,"roanoke":2424,"baton-rouge":2323,"keene":2222,"liupanshui":2727,"chuxiong":2828,"lhasa":2929,"xining":3030,"harbin26":3131,"grand-rapids":2121,"green-bay":2020,"pittsburgh":1919,"orlando":15,"huntsville":28,"tulsa":39,"buckeye":29,"nashville":12,"chicago":11,"st-joseph":10,"anchorage":9,"denver":8,"atlanta":7,"honolulu":6,"indianapolis":5,"san-francisco":4,"new-york":3,"cleveland":2,"delaware":21,"connecticut":22,"massachusetts":23,"minnesota":24,"rhode-island":25,"atlantic-city":26,"louisville":27,"omaha":36,"maine":35}.get(state,13))
def ribbon(p,w):
    d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;n=np.stack([-d[:,1],d[:,0]],1)*np.asarray(w)[:,None]/2
    return P(*(p+n),*(p-n)[::-1])
def ribbon_pts(q,w):
    s=spline(q);d=np.gradient(s,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;n=np.stack([-d[:,1],d[:,0]],1)*(w*np.sin(np.pi*np.linspace(0,1,len(s)))**.5+.4)[:,None]/2
    return [*(s+n),*(s-n)[::-1]]
def wave(y,x0,x1,p,w):
    xs=np.linspace(x0,x1,80);t=np.linspace(0,1,80);return ribbon(np.stack([xs,y+5*np.sin(xs/46+p)],1),w*(.3+.7*abs(np.sin(xs/210+p)))*np.sin(np.pi*t)**.35+.4)
def spline(pts,n=40):
    p=np.array(pts,float);p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);t=np.linspace(0,1,n,endpoint=False)[:,None];o=[]
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+[p[-2:-1]])

# flat cut-paper pieces shared by the 2017 RunCN posters: silhouettes only, no outlines, no faces, no highlights (user 2027-01-01: the earlier ones were too cartoonish, the Minnesota poster is the model)
rbn=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
def dash(x,y,w,f,t_=8):return path(ribbon(np.array([[x-w/2,y],[x,y+2],[x+w/2,y]]),np.array([3,t_,3])),f)
def sil(s,c):return re.sub(r'(fill|stroke)="(?!none)[^"]*"',lambda m:m[1]+'="'+c+'"',s)   # any drawing pressed into one flat shape: no eyes, no clothes, no props (user 2027-01-02)
def eave(x,y,w,u,f):return path(f'M{x-w} {y-u*.42} C{x-w*.8} {y-u*.1} {x-w*.55} {y-u*.35} {x-w*.42} {y-u} H{x+w*.42} C{x+w*.55} {y-u*.35} {x+w*.8} {y-u*.1} {x+w} {y-u*.42} L{x+w*.9} {y} H{x-w*.9}Z',f)
if state=='san-antonio':
    BG,INK,PALE=(203,86,50),(50,24,30),(250,232,198);b,k,p=map(h,(BG,INK,PALE))
    TITLE=('德克萨斯',(48,52,868,308),PALE,34);CITY,YEAR,NO=('圣安东尼奥',(446,814,1088,964),50),'2023','RUN50 14'
    PANELS=[(INK,PALE),(PALE,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path(P(*[(1420+(118 if i%2==0 else 46)*math.sin(i*math.pi/5),170-(118 if i%2==0 else 46)*math.cos(i*math.pi/5)) for i in range(10)]),p)  # the lone star
        o+=path(rect(-20,738,1620,800),k)
        f=path('M772 640 L772 372 L934 372 L934 322 L990 322 C1030 318 1040 280 1046 250 C1050 172 1100 146 1150 146 C1200 146 1250 172 1254 250 C1260 280 1270 318 1310 322 L1366 322 L1366 372 L1528 372 L1528 642 L772 642Z',k)
        f+=path(arch(1150,54,516,642),p)+path(arch(1150,40,518,642),b)+path(rect(1147,478,1153,642),k)
        f+=path(' '.join(rect(x-8,440,x+8,642) for x in(1016,1068,1232,1284)),p)+path(rect(984,412,1316,424),p)
        f+=path(arch(1150,26,322,384),b)
        f+=path(' '.join(rect(x-24,440,x+24,506) for x in(856,1444)),b)
        return o+f'<g transform="translate(1168 740) scale(1.06) translate(-1150 -640)">{f}</g>'+path(' '.join([wave(757,60,620,0,7),wave(768,430,980,2,5),wave(757,980,1540,1,7)]),p)
elif state=='pittsburgh':
    BG,INK,PALE=(44,48,58),(22,24,30),(255,242,206);GLD,RIV,STL=(246,190,36),(70,126,176),(132,146,160);b,k,p,g,rv,sl=map(h,(BG,INK,PALE,GLD,RIV,STL));pk,lg,hl=h((118,168,62)),h((176,208,104)),h((62,100,78))
    TITLE=('宾州',(54,54,610,318),GLD,34);CITY,YEAR,NO=('匹兹堡',(498,814,1036,964),90),'2024','RUN50 19'
    PANELS=[(GLD,INK),(INK,PALE),(RIV,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=''
        for x,w,t in((690,70,330),(770,90,210),(870,64,290),(942,100,150),(1052,70,260),(1130,88,330)):o+=path(rect(x,t,x+w,600),sl)+''.join(path(rect(x+12+c*(w-24)/3,y,x+12+c*(w-24)/3+(w-24)/3-8,y+14),b) for c in range(3) for y in range(t+24,560,38))
        o+=path(P((942,152),(992,84),(1042,152)),sl)
        o+=f'<path d="M1180 640 C1260 420 1400 300 1600 250 V640Z" fill="{hl}"/>'+rb([(1250,610),(1400,450),(1600,300)],12,12,p)
        o+=f'<g transform="translate(1420 424) rotate(-39)">'+path(rect(-62,-66,62,-4),h((206,62,46)))+path(rect(-46,-54,-18,-28)+' '+rect(-12,-54,14,-28)+' '+rect(20,-54,46,-28),p)+'</g>'
        o+=f'<path d="M0 610 H1600 V800 H0Z" fill="{rv}"/>'+''.join(path(wave(y,x0,x1,q,7),p) for y,x0,x1,q in((690,40,420,1),(742,520,980,2),(700,1180,1560,3),(760,120,360,4),(764,1120,1420,5)))
        # the yellow bridge between its stone towers
        T=np.linspace(0,1,15);X=250+T*900;top=560-250*np.sin(np.pi*T);bot=560-170*np.sin(np.pi*T)
        o+=path(ribbon(np.stack([X,top],1),np.full(15,24)),g)+path(ribbon(np.stack([X,bot],1),np.full(15,18)),g)
        for i in range(1,14):o+=path(ribbon(np.array([[X[i],top[i]],[X[i],590]]),np.full(2,9)),g)
        for i in range(1,13):o+=path(ribbon(np.array([[X[i],top[i]],[X[i+1],bot[i+1]]]) if i<7 else np.array([[X[i],bot[i]],[X[i+1],top[i+1]]]),np.full(2,8)),g)
        o+=path(rect(0,576,1300,610),g)+path(rect(0,610,1300,620),k)
        for x in(200,1160):o+=path(P((x-54,760),(x+54,760),(x+44,380),(x-44,380)),p)+path(rect(x-62,362,x+62,390)+' '+rect(x-64,560,x+64,584),p)+path(arch(x,18,452,540),b)+f'<circle cx="{x}" cy="338" r="24" fill="{g}"/>'
        return o
elif state=='green-bay':
    BG,INK,PALE=(150,196,110),(18,56,44),(255,246,222);CHE,GRN,RED=(252,196,44),(28,92,66),(226,84,52);b,k,p,c,g,rd=map(h,(BG,INK,PALE,CHE,GRN,RED));dc,br,sk=h((226,154,24)),h((150,76,38)),h((255,214,172))
    TITLE=('威斯康辛',(54,54,826,274),PALE,18);CITY,YEAR,NO=('绿湾',(560,814,974,964),130),'2024','RUN50 20'
    PANELS=[(CHE,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=f''
        # the stadium bowl and the field
        o+=path(P((0,470),(330,400),(1270,400),(1600,470),(1600,640),(0,640)),g)
        for j in range(3):
            y=430+j*46;o+=''.join(f'<circle cx="{x}" cy="{y+(x//41%2)*6}" r="11" fill="{[c,p,c,dc][(x//46+j)%4]}"/>' for x in range(20+j*18,1600,46) if not(y<440 and (x<230 or x>1370)))
        o+=f'<path d="M0 590 H1600 V800 H0Z" fill="{h((74,150,78))}"/>'+''.join(path(P((x,590),(x+10,590),(x+s_+12,800),(x+s_-4,800)),p) for x,s_ in((120,-120),(400,-70),(1190,70),(1470,120)))
        o+=rb([(96,640),(96,330)],14,14,c)+rb([(20,470),(172,470)],14,14,c)+rb([(24,474),(24,300)],12,12,c)+rb([(168,474),(168,300)],12,12,c)
        # a wedge of cheese as big as a stand
        o+=path(P((690,640),(1010,250),(1530,420),(1530,640)),c)+path(P((690,640),(1530,500),(1530,700),(690,700)),dc)
        o+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{u}" fill="{dc}"/>' for x,y,w,u in((1040,350,52,30),(1230,420,64,34),(960,470,58,32),(1150,520,36,20),(1410,440,36,22)))+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{u}" fill="{k}"/>' for x,y,w,u in((860,664,40,17),(1180,625,62,26),(1420,600,40,24)))
        return o
elif state=='grand-rapids':
    BG,INK,PALE=(122,38,62),(48,14,34),(255,236,204);FIR,BLU,GLD=(250,120,40),(62,130,214),(252,200,64);b,k,p,f,u,g=map(h,(BG,INK,PALE,FIR,BLU,GLD));br,bd,gr=h((196,132,58)),h((140,84,38)),h((66,112,72))
    TITLE=('密歇根',(54,54,678,290),GLD,26);CITY,YEAR,NO=('大急流城',(470,814,1064,964),54),'2024','RUN50 21'
    PANELS=[(FIR,INK),(INK,PALE),(BLU,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c)
        o=''
        # the blue bridge over the river
        o+=f'<path d="M0 560 H1600 V800 H0Z" fill="{h((40,74,134))}"/>'+''.join(path(wave(y,x0,x1,q,7),p) for y,x0,x1,q in((612,30,300,1),(640,1250,1560,2)))
        for s_ in range(6):
            x=-60+s_*290;o+=path(P((x,520),(x+44,430),(x+246,430),(x+290,520),(x+274,520),(x+236,446),(x+54,446),(x+16,520)),u)+''.join(path(ribbon(np.array([[x+a_,c_],[x+b_,d_]]),np.full(2,9)),u) for a_,c_,b_,d_ in((50,440,98,516),(98,516,146,440),(146,440,194,516),(194,516,242,440)))+path(rect(x-12,530,x+14,600),p)
        o+=path(rect(0,512,1600,534),u)
        o+=f'<path d="M0 700 C300 650 1300 650 1600 700 V800 H0Z" fill="{gr}"/>'
        for x,y,z in((50,744,1),(128,716,.8),(210,752,1.1),(310,724,.85),(400,758,1),(486,736,.8),(1290,736,.9),(1370,760,1.1),(1450,722,.85),(1530,752,1)):
            o+=path(rect(x-3,y,x+3,y+44),h((120,160,80)))+''.join(f'<ellipse cx="{x+13*z*np.cos(t):.1f}" cy="{y+13*z*np.sin(t):.1f}" rx="{8*z}" ry="{8*z}" fill="{g}"/>' for t in np.arange(6)*np.pi/3)+f'<circle cx="{x}" cy="{y}" r="{7*z}" fill="{bd}"/>'
        # a salmon leaping up the rapids
        o+='<g transform="translate(1060 360) rotate(-34) scale(1.5)">'+path('M-190 4 C-140 -52 -40 -74 60 -58 C120 -48 164 -22 186 2 C160 28 110 48 56 54 C-40 64 -130 44 -190 4Z M-176 4 L-256 -58 L-236 4 L-256 62Z M-30 -62 L16 -108 L56 -60Z M-40 54 L-16 92 L20 58Z M-120 40 L-112 74 L-80 52Z',f)+path('M130 -40 C116 -20 116 20 132 40 L124 42 C104 20 104 -20 120 -42Z',k)+'</g>'
        o+=''.join(dash(x,y,w,p,11) for x,y,w in((760,640,260),(900,690,340),(640,720,200),(1180,660,260),(1330,720,260),(300,700,240),(430,750,170)))
        return o
elif state=='guiyang': # Fanjing mountain: one rock split at the top, a small temple on each half, clouds below
    BG,INK,PALE=(96,150,128),(18,46,44),(250,246,228);C1,C2,C3=(214,78,52),(62,116,100),(150,190,168);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('贵州',(54,54,470,290),PALE,26);CITY,YEAR,NO=('贵阳',(520,814,1014,964),110),'2018','RUNCN 10'
    PANELS=[(INK,PALE),(C1,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 800 V520 C160 440 300 470 440 560 C600 480 760 520 900 600 H1600 V800Z',v_)+path('M1300 800 V470 C1400 410 1500 440 1600 400 V800Z',v_)
        o+=path('M930 800 C950 660 960 540 984 420 C994 340 1000 262 1040 226 H1126 C1140 300 1136 380 1142 470 L1158 470 C1158 380 1160 300 1172 214 H1266 C1302 270 1310 350 1322 440 C1340 560 1360 680 1386 800Z',k)
        for x,y,z in((1084,226,.8),(1218,214,.86)):o+=path(rect(x-34*z,y-52*z,x+34*z,y+4),u)+eave(x,y-46*z,66*z,42*z,p)
        o+=path(ribbon(spline([(1112,300),(1149,296),(1188,292)]),np.full(81,9)),p)
        for x,y,w,t in((420,640,620,34),(1180,604,560,30),(820,700,760,40),(1420,716,520,36),(160,736,560,38)):o+=f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{t}" rx="{t/2}" fill="{p}"/>'
        return o+path(rect(0,756,1600,800),p)
elif state=='haikou': # an arcade street of old Haikou and two coconut palms
    BG,INK,PALE=(70,178,178),(20,52,66),(255,246,224);C1,C2,C3=(240,136,84),(246,204,110),(44,140,146);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('海南',(54,54,470,290),INK,26);CITY,YEAR,NO=('海口',(520,814,1014,964),110),'2019','TRAVEL'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path(rect(0,690,1600,800),k)
        for i,(x,w,t,c) in enumerate(((520,210,330,p),(730,190,280,v_),(920,230,226,p),(1150,190,300,u),(1340,260,250,p))):
            o+=path(rect(x,t,x+w-6,692),c)+path(f'M{x} {t} V{t-26} H{x+w*.28} C{x+w*.34} {t-70} {x+w*.66} {t-70} {x+w*.72} {t-26} H{x+w-6} V{t}Z',c)+path(rect(x-4,t+4,x+w-2,t+14),k)
            n=3 if w>200 else 2;s=(w-6)/n
            for j in range(n):
                for y in range(int(t)+50,500,104):o+=path(arch(x+s*(j+.5),17,y+14,y+66),k)
            o+=path(rect(x,520,x+w-6,532),k)+''.join(path(arch(x+s*(j+.5),s*.34,604,692),k) for j in range(n))
        def palm(x,y,z,d):
            q=rbn([(x,800),(x+d*26,660),(x+d*20,y+120),(x+d*60,y)],30*z,15*z,k);X=x+d*60
            for a,c,e in((-190,20,-20),(-170,-60,40),(-90,-120,0),(60,-130,10),(160,-70,30),(196,10,-10),(120,70,0),(-120,80,0)):
                s=spline([(X,y),(X+a*.5*z,y+(c-46)*z),(X+a*z,y+(c+50)*z)]);o_=ribbon(s,34*z*np.sin(np.pi*np.linspace(.08,1,len(s)))**.7+2);q+=path(o_,k)
            return q
        return o+palm(330,500,.84,1)+palm(130,590,.6,-1)
elif state=='wuhan19': # the Yellow Crane Tower filling the height of the sheet, one crane crossing
    BG,INK,PALE=(226,120,62),(56,24,32),(255,242,214);C1,C2,C3=(250,196,76),(188,74,44),(238,154,84);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('湖北',(54,54,470,290),PALE,26);CITY,YEAR,NO=('武汉',(520,814,1014,964),110),'2019','RUNCN 8'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # a bowl of hot dry noodles: the taste of the last spring in Wuhan (the Yellow Crane Tower is on the 2017 sheet already)
        o=path('M0 664 H1600 V800 H0Z',v_);X=1110
        o+=f'<ellipse cx="{X}" cy="730" rx="330" ry="26" fill="{k}"/>'+path(rect(X-120,690,X+120,736),p)
        o+=path(f'M{X-330} 440 C{X-320} 600 {X-230} 706 {X-110} 716 H{X+110} C{X+230} 706 {X+320} 600 {X+330} 440Z',p)+path(f'M{X-318} 520 C{X-200} 560 {X+200} 560 {X+318} 520 L{X+304} 566 C{X+190} 606 {X-190} 606 {X-304} 566Z',h((52,110,150)))
        o+=f'<ellipse cx="{X}" cy="440" rx="330" ry="62" fill="{k}"/>'
        o+=path(f'M{X-290} 446 C{X-280} 360 {X-160} 306 {X-10} 300 C{X+150} 300 {X+280} 360 {X+290} 446 C{X+160} 496 {X-160} 496 {X-290} 446Z',u)
        for i in range(9):y=336+i*15;w=120+i*19;o+=rbn([(X-w,y+46),(X-w*.5,y+(i%3)*12),(X-10,y+22-(i%2)*18),(X+w*.5,y+(i%2)*16),(X+w,y+48)],9,9,h((206,128,40)) if i%2 else h((224,152,54)))
        for x,y,a in((-120,372,20),(-60,344,-30),(40,360,40),(110,384,-15),(-20,400,70),(170,402,10),(-180,410,-40),(70,424,30)):o+=f'<rect x="{X+x-17}" y="{y-8}" width="34" height="16" rx="5" fill="{h((96,156,78)) if a>0 else h((196,60,44))}" transform="rotate({a} {X+x} {y})"/>'
        for d in(0,46):o+=path(P((X+70+d,380),(X+84+d,384),(X+330+d*1.5,70),(X+310+d*1.5,62)),k)
        return o+''.join(rbn([(x,270),(x-26,220),(x+18,170),(x-10,110)],6,20,p) for x in(960,1060,1160))
elif state=='dalian': # rows of cut waves and a sea cliff with a hole in it
    BG,INK,PALE=(232,206,160),(16,48,82),(252,248,234);C1,C2,C3=(40,110,150),(98,166,182),(200,96,60);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('辽宁',(54,54,470,290),INK,26);CITY,YEAR,NO=('大连',(520,814,1014,964),110),'2019','RUNCN 11'
    PANELS=[(C3,PALE),(INK,PALE),(C1,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M880 800 V300 C930 240 1010 232 1080 250 C1160 190 1300 170 1400 210 C1490 190 1560 220 1600 210 V800Z',w_)+path('M1030 800 V560 C1040 470 1160 450 1196 540 C1210 600 1200 700 1204 800Z',b)
        o+=''.join(path(ribbon(spline(q),np.linspace(12,5,len(spline(q)))),k) for q in([(1290,250),(1270,360),(1300,470),(1280,560)],[(1420,240),(1440,380),(1410,520)],[(960,290),(970,380),(950,470)],[(1530,240),(1520,340),(1546,430)]))
        for y,c,r,d in((560,v_,92,0),(628,u,104,60),(706,k,116,10)):
            for x in range(-120+d,1800,int(r*1.72)):
                o+=f'<circle cx="{x}" cy="{y+r}" r="{r}" fill="{c}"/>'+f'<circle cx="{x}" cy="{y+r}" r="{r*.74:.0f}" fill="none" stroke="{p}" stroke-width="7"/>'
            o+=path(rect(0,y+r,1600,800),c)
        return o
elif state=='beijing': # a night trail run at Phoenix Ridge: headlamps in a zigzag up the dark mountain
    BG,INK,PALE=(40,56,104),(14,18,44),(255,244,214);C1,C2,C3=(252,196,72),(66,92,150),(28,38,78);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('北京',(54,54,470,290),PALE,26);CITY,YEAR,NO=('凤凰岭',(500,820,1034,958),70),'2019','夜|跑'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 800 V520 L120 440 L210 490 L340 360 L460 470 L560 420 L700 560 L900 640 H1600 V800Z',v_)
        o+=path('M420 800 L640 590 L760 500 L820 380 L900 330 L960 200 L1040 250 L1100 130 L1190 90 L1260 190 L1340 170 L1420 330 L1500 360 L1600 520 V800Z',w_)
        Z=[(700,790),(1010,740),(1330,690),(1060,620),(860,560),(1100,500),(1320,440),(1130,370),(1010,316),(1130,262),(1210,214),(1180,150)]
        z=np.array(Z,float);seg=np.hypot(*np.diff(z,axis=0).T);t=np.r_[0,np.cumsum(seg)];n=46
        for i,s in enumerate(np.linspace(0,t[-1],n)):
            x,y=np.interp(s,t,z[:,0]),np.interp(s,t,z[:,1]);r=12-8*i/n;o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{u}"/>'
        for x,y in((560,150),(700,90),(820,210),(1380,80),(1510,190),(620,290),(330,330),(1460,120)):o+=f'<circle cx="{x}" cy="{y}" r="4" fill="{p}"/>'
        return o+path('M0 800 V700 C200 660 380 720 520 800Z',k)+path('M1180 800 C1300 740 1460 730 1600 700 V800Z',k)
elif state=='harbin19': # the Flood Control Monument with its ring of columns on the Songhua river
    BG,INK,PALE=(160,206,220),(24,52,92),(255,250,236);C1,C2,C3=(222,84,62),(74,140,176),(120,178,200);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('黑龙江',(54,54,652,290),INK,26);CITY,YEAR,NO=('哈尔滨',(500,820,1034,958),70),'2019','RUNCN 3'
    PANELS=[(INK,PALE),(C1,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        X=1090;o=path('M0 640 V580 C200 560 400 590 600 570 C900 550 1300 590 1600 560 V640Z',w_)
        o+=''.join(path(rect(X-500+i*72,470,X-474+i*72,644),p) for i in range(15) if abs(-487+i*72)>70)+path(rect(X-520,444,X+536,474),p)+path(rect(X-520,474,X+536,482),k)
        o+=path(P((X-46,620),(X+46,620),(X+34,190),(X-34,190)),k)+path(rect(X-48,170,X+48,194),k)+path(P((X-60,620),(X+60,620),(X+84,668),(X-84,668)),k)
        o+=path(rect(X-30,130,X+30,172),u)+path(f'M{X-40} 132 C{X-52} 108 {X-34} 82 {X-26} 64 C{X-18} 82 {X-8} 84 {X} 48 C{X+8} 84 {X+18} 82 {X+26} 64 C{X+34} 82 {X+52} 108 {X+40} 132Z',u)
        o+=''.join(path(rect(X-42,y,X+42,y+10),p) for y in(290,420,540))
        o+=path(rect(0,660,1600,800),v_)+path(rect(0,652,1600,668),k)
        return o+''.join(dash(x,y,w,p) for x,y,w in((260,706,260),(560,744,200),(900,716,240),(1260,748,260),(1480,706,160),(120,764,180)))
elif state=='hangzhou': # one stone lantern of the Three Pools standing close in West Lake, Leifeng pagoda small behind
    BG,INK,PALE=(198,212,160),(30,62,54),(250,248,226);C1,C2,C3=(232,120,96),(124,166,134),(160,190,146);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('浙江',(54,54,470,290),INK,26);CITY,YEAR,NO=('杭州',(520,814,1014,964),110),'2019','半马|21K'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 560 V470 C160 410 300 430 440 480 C600 420 760 440 900 500 C1100 440 1400 430 1600 480 V560Z',w_)+path(rect(0,548,1600,800),v_)
        y=470
        for i in range(5):w=46-i*7;o+=path(rect(560-w*.7,y-32,560+w*.7,y),k)+eave(560,y-26,w*1.3,20,k);y-=40
        o+=path(rect(557,y-34,563,y+4),k)
        X=1180;o+=path(P((X-150,800),(X+150,800),(X+110,700),(X-110,700)),k)+path(f'M{X-84} 704 C{X-60} 660 {X-60} 620 {X-92} 590 H{X+92} C{X+60} 620 {X+60} 660 {X+84} 704Z',k)
        o+=f'<ellipse cx="{X}" cy="480" rx="168" ry="128" fill="{k}"/>'+''.join(f'<ellipse cx="{X+d}" cy="480" rx="{r}" ry="46" fill="{u}"/>' for d,r in((0,54),))+''.join(path(ribbon(spline([(X+s*104,392),(X+s*128,480),(X+s*104,568)]),np.full(81,9)),v_) for s in(-1,1))
        o+=path(f'M{X-210} 372 C{X-120} 350 {X-70} 300 {X-46} 250 H{X+46} C{X+70} 300 {X+120} 350 {X+210} 372 L{X+190} 396 H{X-190}Z',k)+path(f'M{X-34} 252 C{X-50} 214 {X-26} 190 {X-22} 168 C{X-12} 140 {X-4} 124 {X} 96 C{X+4} 124 {X+12} 140 {X+22} 168 C{X+26} 190 {X+50} 214 {X+34} 252Z',k)
        return o+''.join(dash(x,y,w,c) for x,y,w,c in((X,724,420,p),(X,752,300,u),(X,776,200,u),(420,620,300,p),(200,690,240,p),(640,724,260,p),(1500,640,180,p)))
elif state=='shanghai': # Shanghai Tower so tall it runs off the sheet, its stairs wound round it
    BG,INK,PALE=(240,196,186),(40,32,78),(255,246,234);C1,C2,C3=(226,70,88),(122,108,176),(206,160,180);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('上海',(54,54,470,290),INK,26);CITY,YEAR,NO=('上海中心',(480,824,1054,954),40),'2019','3398|级'
    PANELS=[(INK,PALE),(C1,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=''.join(path(rect(x,t,x+w,800),w_) for x,w,t in((470,90,600),(580,70,520),(670,110,640),(1380,90,560),(1480,120,620)))
        o+=path(P((740,800),(752,420),(790,400),(800,350),(826,330),(836,280),(842,210),(848,280),(858,330),(884,350),(894,400),(932,420),(944,800)),v_)
        o+=path('M1330 800 L1344 236 L1400 180 H1440 L1470 236 L1484 800Z M1382 226 H1444 L1430 286 H1396Z',v_,'fill-rule="evenodd"')
        o+=path('M960 800 C964 600 984 380 1016 180 C1024 110 1034 40 1046 -20 H1230 C1262 200 1282 500 1290 800Z',k)
        for i in range(11):
            y=770-i*78;a=966+(800-y)*.088;c=1288-(800-y)*.066;o+=path(ribbon(spline([(a,y),((a+c)/2,y-16),(c,y-70)]),np.full(81,13)),u if i%2==0 else p)
        return o+path(rect(0,770,1600,800),k)
elif state=='ningbo': # a bicycle stopped by Dongqian lake
    BG,INK,PALE=(70,110,150),(18,30,52),(250,246,230);C1,C2,C3=(250,178,70),(44,80,118),(120,160,186);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('浙江',(54,54,470,290),PALE,26);CITY,YEAR,NO=('宁波',(520,814,1014,964),110),'2019','RUNCN 12'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 470 C200 380 360 400 520 450 C700 370 900 390 1080 440 C1280 370 1460 390 1600 430 V560 H0Z',w_)+path(rect(0,520,1600,700),v_)+''.join(dash(x,y,w,p) for x,y,w in((180,580,240),(480,620,200),(1480,570,180),(300,656,160)))
        o+=path('M0 800 V694 C400 676 1200 676 1600 694 V800Z',k)
        L=lambda a,c,w=17:path(ribbon(np.array([a,c],float),np.full(2,w)),u)
        for x in(880,1330):o+=f'<circle cx="{x}" cy="540" r="146" fill="none" stroke="{u}" stroke-width="16"/>'+''.join(path(ribbon(np.array([[x-140*math.cos(t),540-140*math.sin(t)],[x+140*math.cos(t),540+140*math.sin(t)]]),np.full(2,4)),u) for t in np.arange(0,math.pi,math.pi/7))
        o+=L((880,540),(1010,330))+L((880,540),(1080,556))+L((1000,300),(1080,556))+L((1016,346),(1256,330))+L((1080,556),(1262,346))+L((1244,270),(1330,540))+f'<circle cx="1080" cy="556" r="30" fill="{u}"/>'
        return o+path('M930 296 C970 270 1030 276 1070 290 C1060 306 1010 308 980 316 C950 318 930 312 930 296Z',u)+rbn([(1244,274),(1300,250),(1350,262),(1344,310),(1300,318)],16,14,u)
elif state=='singapore': # giant supertrees of the bay, the three towers and their long roof small behind
    BG,INK,PALE=(92,56,128),(30,18,58),(255,240,222);C1,C2,C3=(250,128,96),(54,150,140),(132,88,160);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('新加坡',(54,54,652,290),PALE,26);CITY,YEAR,NO=('日落马',(500,820,1034,958),70),'2018','WORLD 1'
    PANELS=[(INK,PALE),(C1,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=''.join(path(P((x,700),(x+14,380),(x+64,380),(x+92,700)),w_) for x in(430,560,690))+path('M392 380 C500 350 740 340 850 356 C830 376 800 386 770 388 H410Z',w_)
        def tree(x,t,z,c):
            q=path(f'M{x-22*z} 800 C{x-16*z} {t+300*z} {x-18*z} {t+170*z} {x-34*z} {t+110*z} H{x+34*z} C{x+18*z} {t+170*z} {x+16*z} {t+300*z} {x+22*z} 800Z',c)
            for a in np.linspace(-1,1,11):q+=rbn([(x+a*26*z,t+150*z),(x+a*70*z,t+70*z),(x+a*190*z,t+10*z*(1-abs(a))-6)],9*z,6*z,c)
            return q+path(f'M{x-200*z} {t} C{x-100*z} {t+34*z} {x+100*z} {t+34*z} {x+200*z} {t} L{x+196*z} {t-14*z} C{x+100*z} {t+14*z} {x-100*z} {t+14*z} {x-196*z} {t-14*z}Z',c)
        o+=path('M0 800 V700 C300 660 900 680 1600 690 V800Z',k)
        return o+tree(1440,330,.9,v_)+tree(930,430,.72,v_)+tree(1180,170,1.16,u)
elif state=='bangkok': # temple roofs, one over another, each with its curled golden tip
    BG,INK,PALE=(24,110,120),(14,38,56),(255,246,222);C1,C2,C3=(250,186,60),(216,76,48),(40,142,142);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('泰国',(54,54,470,290),PALE,26);CITY,YEAR,NO=('曼谷',(520,814,1014,964),110),'2019','WORLD 2'
    PANELS=[(C2,PALE),(INK,PALE),(C1,INK)];BAND,LINE=INK,PALE
    def art():
        o=path('M610 800 C640 690 650 620 660 560 C676 480 690 420 700 300 L706 190 L712 300 C722 420 736 480 752 560 C762 620 772 690 802 800Z',u)+''.join(path(rect(706-w,y,706+w,y+9),k) for y,w in((470,30),(540,46),(620,54),(700,72)))
        def roof(x,y,w,hh):
            q=path(P((x-w,y+hh),(x,y),(x+w,y+hh)),u)+path(P((x-w+46,y+hh),(x,y+46*hh/w+14),(x+w-46,y+hh)),v_)
            for s in(-1,1):q+=rbn([(x+s*(w-6),y+hh-4),(x+s*(w+24),y+hh+2),(x+s*(w+40),y+hh-34)],20,5,u)
            return q+rbn([(x,y+14),(x+4,y-30),(x-14,y-72)],20,4,u)
        X=1170
        o+=path(rect(X-250,560,X+250,800),p)+roof(X,170,190,190)+roof(X,262,270,230)+roof(X,372,350,230)
        o+=path(rect(X-300,596,X+300,612),k)+''.join(path(rect(X+d-13,612,X+d+13,800),v_) for d in(-226,-136,136,226))+path(arch(X,54,690,800),k)
        return o+path(rect(0,764,1600,800),k)
elif state=='mexico': # the stepped Pyramid of the Sun and a string of cut-paper flags
    BG,INK,PALE=(244,176,52),(58,22,46),(255,244,218);C1,C2,C3=(214,48,88),(24,142,132),(226,110,40);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('墨西哥',(54,54,652,290),INK,26);CITY,YEAR,NO=('墨西哥城',(480,824,1054,954),40),'2025','WORLD 3'
    PANELS=[(C1,PALE),(INK,PALE),(C2,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 800 V660 C200 600 420 620 600 660 H1600 V800Z',w_)
        for i,(w,y) in enumerate(((560,690),(460,600),(360,510),(262,426),(170,350))):o+=path(P((1060-w,y+92 if i else 800),(1060+w,y+92 if i else 800),(1060+w-52,y),(1060-w+52,y)),k)+path(rect(1060-w+50,y,1060+w-50,y+9),w_)
        o+=path(P((1000,800),(1120,800),(1092,350),(1028,350)),w_)+''.join(path(rect(1028-(y-350)*.062,y,1092+(y-350)*.062,y+7),k) for y in range(372,800,26))
        q=[(700,70),(1000,128),(1300,130),(1620,60)];s=spline(q);o+=path(ribbon(s,np.full(len(s),5)),k)
        for j,i in enumerate(range(6,len(s)-6,15)):
            x,y=s[i];c=(u,v_,p)[j%3];o+=path(f'M{x-44:.0f} {y:.0f} H{x+44:.0f} V{y+92:.0f} '+' '.join(f'L{x+44-11-22*n:.0f} {y+108:.0f} L{x+44-22-22*n:.0f} {y+92:.0f}' for n in range(4))+'Z',c)+''.join(path(P((x+d,y+28),(x+d+12,y+44),(x+d,y+60),(x+d-12,y+44)),b) for d in(-22,22))
        return o
elif state=='pisa': # the Leaning Tower, leaning
    BG,INK,PALE=(132,178,206),(30,44,72),(255,250,238);C1,C2,C3=(206,86,60),(104,150,88),(168,202,220);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('意大利',(54,54,652,290),INK,26);CITY,YEAR,NO=('比萨',(520,814,1014,964),110),'2025','WORLD 4'
    PANELS=[(C2,INK),(INK,PALE),(C1,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 800 V650 C240 610 500 640 760 660 C1000 640 1300 640 1600 650 V800Z',v_)
        o+=path(P((500,664),(500,520),(590,470),(680,520),(680,664)),p)+path(P((486,524),(590,462),(694,524)),u)+path(arch(590,24,600,664),k)+path(rect(680,560,860,664),p)+path(rect(674,546,866,562),u)+''.join(path(arch(x,12,610,664),k) for x in(716,770,824))
        g=path(rect(-132,-96,132,0),p)+''.join(path(arch(x,17,-58,-6),k) for x in(-96,-48,0,48,96));y=-96
        for i in range(6):
            g+=path(rect(-142,y-12,142,y),k)+path(rect(-132,y-76,132,y-12),p)+''.join(path(arch(x,11,y-50,y-14),k) for x in range(-112,113,32));y-=76
        g+=path(rect(-142,y-12,142,y),k)+path(rect(-94,y-70,94,y-12),p)+''.join(path(arch(x,13,y-44,y-14),k) for x in(-62,-20,20,62))+path(rect(-102,y-82,102,y-70),k)
        return o+f'<g transform="translate(1130 704) rotate(6.5)">{g}</g>'+path('M940 720 C1060 690 1220 690 1320 716 C1400 740 1200 760 1120 756 C1040 756 960 744 940 720Z',k)
elif state=='yuanan':
    BG,INK,PALE=(156,190,188),(24,58,52),(250,240,214);GOLD,MID=(238,184,44),(70,118,104);b,k,p,g,m=map(h,(BG,INK,PALE,GOLD,MID));g2=h((214,154,30))
    TITLE=('湖北',(48,52,470,308),INK,20);CITY,YEAR,NO=('远安',(552,814,982,964),90),'2017','半马|21K'
    PANELS=[(INK,PALE),(GOLD,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 800 V470 C90 430 170 330 270 352 C360 372 420 452 520 440 C640 424 700 240 820 206 C900 186 940 286 1010 300 C1090 314 1130 196 1230 176 C1340 156 1400 300 1480 318 C1540 330 1570 300 1600 286 V800Z',m)
        o+=path('M0 800 V520 C140 470 260 500 400 486 C560 470 640 410 780 420 C930 430 1010 500 1160 480 C1320 458 1430 400 1600 430 V800Z',k)+path('M0 800 V566 C300 540 600 536 860 540 C1120 544 1380 540 1600 556 V800Z',g)
        for x in(-900,-420,-40,250,480,660,1100,1290,1530,1850,2300):o+=path(ribbon(np.array([[884+(x-884)*.16,546],[x,800]],float),np.array([2,16])),g2)
        return o+path('M884 541 C830 570 1010 596 960 640 C900 690 640 700 560 800 H900 C930 720 1130 690 1120 630 C1110 584 880 580 896 541Z',p)
elif state=='wuhan17':
    BG,INK,PALE=(74,104,134),(22,34,54),(244,238,222);GOLD,MID=(232,178,58),(52,78,106);b,k,p,g,m=map(h,(BG,INK,PALE,GOLD,MID))
    TITLE=('湖北',(48,52,470,308),PALE,20);CITY,YEAR,NO=('武汉',(552,814,982,964),90),'2017','半马|21K'
    PANELS=[(INK,PALE),(GOLD,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);X=1130;o=''
        for i in range(34): # slanting rain
            x=560+(i*331)%1080;y=40+(i*197)%520;o+=ln((x,y),(x-22,y+66),5,m)
        for i in range(12):x=30+(i*131)%520;y=350+(i*97)%200;o+=ln((x,y),(x-22,y+66),5,m)
        o+=path('M560 800 V640 C760 600 860 500 1010 484 H1250 C1400 500 1480 596 1600 620 V800Z',m)
        # the Yellow Crane Tower, one flat gold shape
        for y,w,bw,u in((486,186,118,50),(410,162,98,46),(338,138,80,44),(268,114,62,42),(204,90,0,0)):
            if bw:o+=path(rect(X-bw,y-34,X+bw,y+10),g)+eave(X,y-26,w,u,g)
        o+=path(P((X-44,184),(X+44,184),(X+6,104),(X-6,104)),g)+ln((X,64),(X,110),8,g)+eave(X,196,92,30,g)
        for y in(482,406,334,266):o+=''.join(path(rect(X+j*26-5,y-22,X+j*26+5,y-2),b) for j in range(-3 if y>380 else -2,4 if y>380 else 3))
        # the truss bridge right across
        o+=path(rect(0,574,1600,590),k)+path(rect(0,646,1600,664),k)+''.join(ln((x,586),(x+46,652),9,k)+ln((x+92,586),(x+46,652),9,k) for x in range(-20,1600,92))
        o+=path(rect(0,738,1600,800),k)+''.join(path(P((x-24,660),(x+24,660),(x+34,750),(x-34,750)),k) for x in(150,520,890,1260,1560))
        return o+''.join(dash(x,y,w,p) for x,y,w in((330,758,170),(700,770,120),(1120,758,200),(1440,772,120)))
elif state=='changzhi17':
    BG,INK,PALE=(208,92,44),(44,26,28),(252,232,190);SUN,MID=(246,190,86),(172,66,36);b,k,p,s_,m=map(h,(BG,INK,PALE,SUN,MID))
    TITLE=('山西',(54,54,470,290),PALE,26);CITY,YEAR,NO=('长治',(552,814,982,964),90),'2017','RUNCN 1'
    PANELS=[(INK,PALE),(SUN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        X=1090;o=path('M640 800 V470 L700 452 L716 330 L792 318 L806 210 L900 196 L912 128 L1040 118 L1052 84 L1240 92 L1252 150 L1350 158 L1366 262 L1450 268 L1462 352 L1600 366 V800Z',s_)  # the Taihang cliffs, step upon step
        o+=''.join(path(ribbon(np.array([[x0,y],[x1,y+6]],float),np.full(2,7)),m) for x0,x1,y in((820,930,262),(1262,1346,226),(730,900,372),(1290,1440,330),(716,880,452),(1310,1580,424),(930,1020,176),(1150,1236,140)))
        o+=path('M0 800 V610 C200 560 380 600 560 560 C740 520 860 560 1010 540 C1240 510 1420 560 1600 500 V800Z',m)
        # the Shangdang gate: wall, two roofs, the arch left open to the sun
        o+=path(f'M{X-190} 640 L{X-164} 428 H{X+164} L{X+190} 640 H{X+48} V548 A48 48 0 0 0 {X-48} 548 V640Z',k)+path(rect(X-178,418,X+178,434),k)+''.join(path(rect(x-9,404,x+9,420),k) for x in range(X-168,X+170,42))
        o+=path(rect(X-112,330,X+112,420),k)+eave(X,346,176,60,k)+path(rect(X-82,230,X+82,300),k)+eave(X,246,138,76,k)+path(rect(X-7,150,X+7,176),k)
        o+=''.join(path(rect(x-9,352,x+9,400),s_) for x in range(X-84,X+85,42))+''.join(path(rect(x-8,254,x+8,284),s_) for x in range(X-57,X+58,38))
        # the long climb
        return o+path('M0 800 V742 C360 720 760 668 1090 630 C1300 606 1460 590 1600 560 V800Z',k)+''.join(path(ribbon(np.array([[x,800-(x/1600)*196-4],[x+96,800-((x+96)/1600)*200-6]]),np.array([7,7])),s_) for x in range(250,1600,190))
elif state=='wuhan18':
    BG,INK,PALE=(250,206,62),(22,40,104),(255,246,214);RED,LAKE,HILL=(228,82,46),(52,104,186),(236,170,40);b,k,p,r_,la,hl=map(h,(BG,INK,PALE,RED,LAKE,HILL))
    TITLE=('湖北',(48,52,470,308),INK,20);CITY,YEAR,NO=('武汉',(552,814,982,964),90),'2018','RUNCN 8'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # the Chu City gate above East Lake at sunset, and the students' kayaks lined up in a fan on the water
        o=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{p}"/>' for x,y,w in((620,150,330),(700,184,360),(560,300,200),(620,334,230),(1000,84,230),(1290,210,0)) if w)+path('M0 800 V520 C160 470 330 486 520 524 C700 556 900 560 1060 540 C1260 500 1440 430 1600 420 V800Z',hl)+path(rect(0,574,1600,800),la)
        def tower(x,y,z):
            q=path(rect(x-46*z,y-96*z,x+46*z,y),k)+eave(x,y-92*z,92*z,40*z,k)+path(rect(x-34*z,y-176*z,x+34*z,y-120*z),k)+eave(x,y-168*z,78*z,38*z,k)
            return q+path(f'M{x-34*z} {y-200*z} L{x} {y-262*z} L{x+34*z} {y-200*z}Z',k)+path(rect(x-3*z,y-290*z,x+3*z,y-250*z),k)+''.join(path(rect(x+v*z-7*z,y-166*z,x+v*z+7*z,y-132*z),b) for v in(-18,0,18))
        # wall, gate and the small corner tower standing in the lake
        o+=path('M1060 574 L1076 438 H1600 V574Z',k)+path(arch(1330,40,506,574),b)+path('M700 574 L716 470 H836 L852 574Z',k)+path('M836 574 V496 H1070 V574Z',k)
        o+=''.join(path(rect(x,424,x+20,442),k) for x in range(1078,1600,36))+''.join(path(rect(x,482,x+16,498),k) for x in range(846,1060,32))+''.join(path(rect(x,456,x+16,472),k) for x in range(718,830,30))
        o+=path(rect(1176,372,1484,440),k)+eave(1330,384,214,54,k)+''.join(path(rect(x,396,x+22,426),b) for x in range(1200,1470,42))
        o+=tower(1206,340,.84)+tower(1454,340,.84)+path(rect(748,420,804,472),k)+eave(776,424,74,34,k)+path('M748 396 L776 346 L804 396Z',k)+path(rect(774,322,778,352),k)
        for x in(930,984,1038):o+=path(rect(x,430,x+5,500),k)+path(f'M{x+5} 432 L{x+36} 444 L{x+5} 458Z',p)
        for x,y,w in((1180,640,230),(1420,690,190),(1010,620,150),(1300,742,260),(900,700,150),(80,620,170)):o+=dash(x,y,w,p,7)
        for x,y,w in((900,596,210),(884,624,130)):o+=dash(x,y,w,r_,9)
        # three kayaks crossing the lake
        for x,y,z,c in((300,700,1.0,r_),(560,646,.72,p),(640,752,1.1,b)):
            o+=path(f'M{x-118*z} {y-10*z} C{x-60*z} {y+2*z} {x+60*z} {y+2*z} {x+118*z} {y-10*z} C{x+92*z} {y+20*z} {x+50*z} {y+24*z} {x} {y+24*z} C{x-50*z} {y+24*z} {x-92*z} {y+20*z} {x-118*z} {y-10*z}Z',c)
            o+=path(f'M{x-20*z} {y} C{x-22*z} {y-34*z} {x-12*z} {y-44*z} {x+2*z} {y-44*z} C{x+16*z} {y-44*z} {x+22*z} {y-30*z} {x+20*z} {y}Z',k)+f'<circle cx="{x+4*z:.0f}" cy="{y-60*z:.0f}" r="{13*z:.1f}" fill="{k}"/>'
            o+=rbn([(x-62*z,y+14*z),(x+4*z,y-26*z),(x+70*z,y-64*z)],5*z,5*z,k)+''.join(f'<ellipse cx="{x+v*z:.0f}" cy="{y+w*z:.0f}" rx="{19*z:.0f}" ry="{7*z:.0f}" transform="rotate(-30 {x+v*z:.0f} {y+w*z:.0f})" fill="{k}"/>' for v,w in((-68,18),(76,-67)))+dash(x-10*z,y+38*z,200*z,p,5)
        return o
elif state=='xian': # flat silhouettes: the Big Wild Goose Pagoda before a big moon, the city wall with its battlements, a row of red lanterns
    BG,INK,PALE=(66,40,78),(26,18,36),(255,244,220);GOLD,RED,FAR,MOON=(226,162,58),(206,58,44),(92,58,98),(246,226,184);b,k,p,g_,r_,f_,m_=map(h,(BG,INK,PALE,GOLD,RED,FAR,MOON))
    TITLE=('陕西',(54,54,470,290),PALE,26);CITY,YEAR,NO=('西安',(520,814,1014,964),110),'2019','半马|21K'
    PANELS=[(RED,PALE),(INK,PALE),(GOLD,INK)];BAND,LINE=INK,GOLD
    def art():
        X=930;o=''.join(path(P((X-10,600),(X+10,600),(a+c,0),(a-c,0)),m_,'opacity="%.2f"'%q) for a,c,q in((480,70,.16),(700,54,.26),(1180,58,.26),(1420,76,.16)))  # the light beams of the night show
        o+=path('M0 800 V560 C120 540 220 470 330 486 C430 500 520 566 640 560 C800 552 900 590 1060 566 C1220 542 1330 468 1440 480 C1510 488 1560 510 1600 512 V800Z',f_)
        y=640
        for i in range(7):                                                       # seven square storeys, each a little smaller, with a thin eave
            w=150-i*15.5;hh=74-i*4.6;n=w-8
            o+=path(P((X-w,y),(X+w,y),(X+n-4,y-hh),(X-n+4,y-hh)),g_)+path(P((X-w-15,y-hh+4),(X+w+15,y-hh+4),(X+w-3,y-hh-9),(X-w+3,y-hh-9)),k)
            o+=path(f'M{X-13} {y-6} V{y-hh*.52:.0f} A13 13 0 0 1 {X+13} {y-hh*.52:.0f} V{y-6}Z',k)
            y-=hh+5
        o+=path(P((X-42,y-4),(X+42,y-4),(X+8,y-44),(X-8,y-44)),g_)+path(P((X-7,y-40),(X+7,y-40),(X+2,y-96),(X-2,y-96)),g_)+f'<circle cx="{X}" cy="{y-60:.0f}" r="11" fill="{g_}"/>'
        o+=path(rect(0,664,1600,800),k)+''.join(path(rect(x,628,x+62,668),k) for x in range(-20,1600,96))+path(rect(0,690,1600,695),b)
        for x in(150,440,1330,1510):                                            # lantern poles as along the real course
            o+=path(rect(x-5,392,x+5,800),k)+''.join(f'<ellipse cx="{x}" cy="{v}" rx="33" ry="26" fill="{r_}"/>'+path(rect(x-13,v-31,x+13,v-25),g_)+path(rect(x-13,v+25,x+13,v+31),g_) for v in(442,508,574))+path(P((x-3,604),(x+3,604),(x+5,628),(x-5,628)),g_)
        return o
elif state=='lanzhou': # flat silhouettes like the Hefei and Minnesota posters: one big Yellow River water wheel, the old iron bridge, the white pagoda on its hill
    BG,INK,PALE=(228,196,138),(44,30,26),(255,248,230);RIV,TEA,FAR,SUN=(178,98,44),(16,104,112),(196,150,92),(250,236,198);b,k,p,r_,t_,f_,s_=map(h,(BG,INK,PALE,RIV,TEA,FAR,SUN))
    TITLE=('甘肃',(54,54,470,290),INK,26);CITY,YEAR,NO=('兰州',(520,814,1014,964),110),'2018','RUNCN 9'
    PANELS=[(TEA,PALE),(INK,PALE),(RIV,PALE)];BAND,LINE=INK,PALE
    def art():
        X,Y,R_=1170,420,404  # the wheel fills the sheet and runs off its top
        o=''
        o+=path('M0 800 V520 C180 516 300 500 420 462 C500 434 560 412 622 412 C700 412 760 470 860 490 C960 508 1040 514 1120 512 C1300 504 1440 440 1600 452 V800Z',f_)
        o+='<g transform="translate(360 0)">'+path(P((236,424),(246,350),(278,350),(288,424)),p)+''.join(path(P((236+i*3,352-i*22),(288-i*3,352-i*22),(280-i*3,338-i*22),(244+i*3,338-i*22)),p) for i in range(5))+path(P((256,246),(268,246),(262,214)),p)+'</g>'
        L=592;o+=path(rect(0,L,1600,800),r_)
        q=''.join(path(f'M{x} 560 Q{x+150} 430 {x+300} 560 L{x+288} 560 Q{x+150} 448 {x+12} 560Z',t_)+''.join(path(rect(x+u-4,560-130*(1-((u-150)/150)**2)*.5-2,x+u+4,562),t_) for u in range(50,300,50)) for x in(-20,280,580))
        o+=q+path(rect(-20,556,900,574),t_)+''.join(path(rect(x-13,572,x+13,628),t_) for x in(280,580))
        o+=''.join(dash(x,y,w,p,7) for x,y,w in((230,668,230),(520,700,170),(90,722,120)))
        w=f'<circle cx="{X}" cy="{Y}" r="{R_}" fill="none" stroke="{k}" stroke-width="20"/><circle cx="{X}" cy="{Y}" r="{R_-62}" fill="none" stroke="{k}" stroke-width="12"/><circle cx="{X}" cy="{Y}" r="92" fill="none" stroke="{k}" stroke-width="10"/>'
        for i in range(16):
            a=i*22.5;w+=f'<g transform="translate({X} {Y}) rotate({a})"><rect x="-5" y="{-R_-4}" width="10" height="{R_}" fill="{k}"/>'+path(P((-44,-R_-4),(26,-R_-40),(40,-R_-16),(-30,-R_+22)),k)+'</g>'
        w+=f'<circle cx="{X}" cy="{Y}" r="38" fill="{k}"/>'+path(P((X-20,Y),(X+20,Y),(X+190,800),(X+136,800),(X,Y+84),(X-136,800),(X-190,800)),k)
        return o+w+path('M700 800 V752 C880 730 1040 736 1180 726 C1340 714 1480 690 1600 696 V800Z',k)
elif state=='wuxi':
    BG,INK,PALE=(184,202,184),(34,62,58),(250,240,232);PINK,LAKE,FAR=(232,128,154),(120,158,150),(152,180,166);b,k,p,pk,la,fr_=map(h,(BG,INK,PALE,PINK,LAKE,FAR))
    TITLE=('江苏',(48,52,470,308),INK,20);CITY,YEAR,NO=('无锡',(552,814,982,964),90),'2018','RUNCN 7'
    PANELS=[(INK,PALE),(PINK,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=''
        o+=path('M0 520 C140 470 260 476 380 500 C520 440 660 430 800 486 C960 436 1120 452 1260 496 C1400 462 1520 470 1600 490 V580 H0Z',fr_)+path(rect(0,556,1600,800),la)
        # the long stone bridge of Turtle Head Isle: one pale arch and its ring in the water
        o+=path('M0 566 H110 C190 556 236 470 330 470 C424 470 470 556 550 566 H800 V598 H0Z',p)+path('M262 598 C262 520 292 500 330 500 C368 500 398 520 398 598 C398 676 368 690 330 690 C292 690 262 676 262 598Z',la)
        o+=path(ribbon(spline([(0,548),(110,548),(190,522),(330,452),(470,522),(550,548),(800,548)]),np.full(241,5)),k)
        # an old Taihu fishing boat: three battened sails on one dark hull
        def sail(x,y0,y1,w,f):
            q=path(f'M{x-6} {y0} L{x+w*.72} {y0+34} C{x+w} {(y0+y1)/2} {x+w*.98} {y1-60} {x+w*.86} {y1} L{x-w*.2} {y1-10} C{x-w*.28} {(y0+y1)/2} {x-w*.16} {y0+60} {x-6} {y0}Z',f)
            for i in range(1,6):yy=y0+(y1-y0)*i/6;q+=path(ribbon(np.array([[x-w*.24,yy-8],[x+w*.96,yy+10]],float),np.full(2,5)),b)
            return q+path(rect(x-8,y0-30,x+2,y1+50),k)
        o+=sail(1010,236,590,150,k)+sail(820,330,596,104,k)+sail(1230,318,592,110,k)
        o+=path('M726 606 C860 636 1230 640 1404 590 C1392 648 1350 676 1290 680 H850 C790 676 744 650 726 606Z',k)
        for x,y,w in((690,716,190),(1060,722,330),(1440,690,190),(520,752,150),(150,744,190),(1330,762,210)):o+=dash(x,y,w,p,7)
        # cherry boughs come in from the upper right, over the sails
        B_=[([(1640,40),(1490,96),(1330,104),(1180,74),(1060,86)],20,5),([(1490,96),(1420,170),(1330,214),(1270,216)],11,4),([(1640,250),(1550,300),(1480,380),(1440,470)],15,4),([(1330,104),(1262,34),(1200,10)],9,4)]
        for q,w0,w1 in B_:o+=path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),k)
        def bloom(x,y,r,a,f):
            q=''
            for j in range(5):
                t=a+j*2*math.pi/5;cx,cy=x+r*.62*math.sin(t),y-r*.62*math.cos(t);q+=f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*.43:.1f}" ry="{r*.56:.1f}" transform="rotate({math.degrees(t):.0f} {cx:.1f} {cy:.1f})" fill="{f}"/>'
            return q+f'<circle cx="{x}" cy="{y}" r="{r*.19:.1f}" fill="{k}"/>'
        for i,(x,y,r) in enumerate(((1560,60,58),(1462,126,46),(1386,78,52),(1292,112,44),(1204,66,48),(1108,92,38),(1410,206,44),(1318,226,38),(1586,290,52),(1510,344,44),(1466,424,40),(1586,176,40),(1236,18,34),(1500,20,36),(1060,62,26),(1420,492,24))):o+=bloom(x,y,r,i*.7,p if i%3==1 else pk)
        for x,y,a in((1120,190,20),(960,170,60),(1360,330,110),(640,250,40),(1400,600,80),(560,420,15),(700,640,70),(460,650,30)):o+=f'<ellipse cx="{x}" cy="{y}" rx="9" ry="15" transform="rotate({a} {x} {y})" fill="{pk}"/>'
        return o
elif state=='xiamen':
    BG,INK,PALE=(126,156,178),(22,38,70),(246,241,226);COR,SEA,FAR=(232,90,70),(66,106,136),(98,132,158);b,k,p,c_,se,fr_=map(h,(BG,INK,PALE,COR,SEA,FAR))
    TITLE=('福建',(48,52,470,308),INK,20);CITY,YEAR,NO=('厦门',(552,814,982,964),90),'2018','RUNCN 6'
    PANELS=[(INK,PALE),(COR,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);o=''
        for i in range(44):x=520+(i*331)%1120;y=20+(i*197)%560;o+=ln((x,y),(x-24,y+72),5,fr_)      # slanting rain over the strait
        for i in range(12):x=30+(i*131)%470;y=330+(i*97)%170;o+=ln((x,y),(x-24,y+72),5,fr_)
        o+=path('M0 560 C60 540 120 500 190 486 C226 430 300 424 336 476 C420 492 520 540 640 560Z',fr_)+path('M860 560 C960 528 1060 520 1160 500 C1290 470 1440 500 1600 470 V560Z',fr_)
        # the twin sail towers by the university, one plain shape each
        for x,t_,f in((1186,92,1),(1328,128,-1)):
            s=lambda v:x+f*v
            o+=path(f'M{s(-46)} 580 C{s(-58)} 420 {s(-60)} 250 {s(-26)} {t_+34} C{s(-8)} {t_+14} {s(18)} {t_+4} {s(44)} {t_} C{s(30)} {t_+96} {s(70)} 300 {s(62)} 580Z',k)+path(ribbon(spline([(s(16),t_+62),(s(-4),t_+190),(s(24),400),(s(10),572)]),np.linspace(4,13,121)),p)
        o+=path('M940 580 V536 H986 V508 H1040 V540 H1090 V500 H1130 V580Z M1400 580 V520 H1452 V492 H1500 V540 H1560 V512 H1600 V580Z',k)
        o+=path(rect(0,556,1600,800),se)+path('M700 572 C900 556 1300 552 1600 566 V590 C1300 582 960 584 700 572Z',k)
        for x,y,w in((180,596,190),(470,620,150),(1180,612,230),(1440,640,180),(820,602,140)):o+=dash(x,y,w,p,7)
        # the swallow-tail roofs of Xiamen University in front, coral over one dark wall
        X=440
        def roof(y0,r,y1,e):return path(f'M{X-r-46} {y0-44} C{X-r-20} {y0-8} {X-r+30} {y0+6} {X-r+90} {y0+6} H{X+r-90} C{X+r-30} {y0+6} {X+r+20} {y0-8} {X+r+46} {y0-44} C{X+r+34} {y0+10} {X+e-50} {y1-56} {X+e+26} {y1-40} C{X+e} {y1-10} {X+e-40} {y1} {X+e-90} {y1} H{X-e+90} C{X-e+40} {y1} {X-e} {y1-10} {X-e-26} {y1-40} C{X-e+50} {y1-56} {X-r-34} {y0+10} {X-r-46} {y0-44}Z',c_)
        o+=path(rect(X-400,640,X+400,800),k)+path(rect(X-190,520,X+190,580),k)+roof(560,330,656,440)+roof(430,140,528,236)
        o+=path(rect(X-210,566,X+210,574),p)+path(rect(X-60,434,X+60,441),p)
        o+=''.join(path(arch(X+j*104,26,712,800),p if j%2 else c_) for j in range(-3,4))+''.join(path(rect(X+j*64-11,538,X+j*64+11,560),p) for j in range(-2,3))
        return o
elif state=='harbin18': # a tray of dumplings and a rolling pin: the dumpling stand at kilometre 38
    BG,INK,PALE=(36,138,184),(18,34,70),(255,246,226);C1,C2,C3=(206,44,46),(226,160,86),(20,104,150);b,k,p,u,v_,w_=map(h,(BG,INK,PALE,C1,C2,C3))
    TITLE=('黑龙江',(54,54,652,268),PALE,26);CITY,YEAR,NO=('哈尔滨',(508,820,1026,958),80),'2018','RUNCN 3'
    PANELS=[(C1,PALE),(INK,PALE),(C1,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path('M0 610 H1600 V800 H0Z',u)+path(rect(0,604,1600,616),p)
        def dump(x,y,z,c=p,f=k): # half-moon body under a pleated rim
            T=np.linspace(0,1,15);rim=[(x+(-178+356*t)*z,y+(-8-128*np.sin(np.pi*t)**.8-(13 if i%2 else 0))*z) for i,t in enumerate(T)]
            s=path('M%.0f %.0f '%rim[0]+' '.join('L%.0f %.0f'%q for q in rim[1:])+f' C{x+196*z:.0f} {y+52*z:.0f} {x+120*z:.0f} {y+74*z:.0f} {x:.0f} {y+74*z:.0f} C{x-120*z:.0f} {y+74*z:.0f} {x-196*z:.0f} {y+52*z:.0f} {rim[0][0]:.0f} {rim[0][1]:.0f}Z',c)
            for t in(.2,.32,.44,.56,.68,.8):X_=x+(-178+356*t)*z;Y_=y+(-112*np.sin(np.pi*t)**.8)*z;s+=path(ribbon(np.array([[X_,Y_+10*z],[x+(X_-x)*.86,Y_+52*z]]),np.array([9*z,2])),f)
            return s
        # the board, seen from the side, with two rows of dumplings on it
        o+=path('M690 622 H1560 L1520 676 H730Z',v_)+path(rect(760,676,820,712),k)+path(rect(1430,676,1490,712),k)
        o+=''.join(dump(x,470,.66,h((188,224,236)),w_) for x in(960,1210,1440))
        o+=''.join(dump(x,566,.84) for x in(860,1130,1400))
        # the rolling pin in front
        o+='<g transform="translate(350 668) rotate(-7)">'+path('M-176 -34 C-120 -46 120 -46 176 -34 V34 C120 46 -120 46 -176 34Z',v_)+path(rect(-252,-13,-176,13)+' '+rect(176,-13,252,13),k)+path(rect(-176,-34,-164,34)+' '+rect(164,-34,176,34),k)+'</g>'
        for x,y,w in((470,752,260),(980,752,300),(1380,742,220),(640,690,90)):o+=dash(x,y,w,p,8)
        return o
elif state=='harbin17':
    BG,INK,PALE=(230,164,152),(20,58,54),(252,240,222);RED,FAR,WET=(190,52,46),(204,122,118),(52,98,92);b,k,p,rd,fr_,we=map(h,(BG,INK,PALE,RED,FAR,WET))
    TITLE=('黑龙江',(54,54,652,268),INK,26);CITY,YEAR,NO=('哈尔滨',(508,820,1026,958),80),'2017','RUNCN 3'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        X=1080;o=''
        for x,y,z,q in((720,150,1.0,1),(820,250,.8,1),(660,300,.7,1),(880,120,.62,1),(560,210,.6,1),(1330,130,1.1,-1),(1440,230,.85,-1),(1290,250,.6,-1),(1500,120,.6,-1),(1540,330,.7,-1),(770,390,.6,1),(1400,370,.55,-1)):   # the pigeons of the cathedral square
            f=lambda *u:' '.join('%.0f %.0f'%(x+q*v*z,y+w*z) for v,w in u)
            o+=path('M'+f((52,-4))+' C'+f((40,-16),(26,-12),(18,-6))+' C'+f((10,-34),(-8,-52),(-30,-58))+' C'+f((-26,-36),(-22,-18),(-16,-2))+' L'+f((-50,14))+' L'+f((-22,16))+' C'+f((6,20),(30,14),(52,-4))+'Z',p)
        # low roofs of the old town
        o+=path('M0 640 V520 H70 V486 H150 L176 456 L202 486 H300 V532 H380 V500 L420 462 L460 500 V540 H560 V508 H640 V548 H1600 V640Z',fr_)+path('M1380 640 V508 H1440 L1470 472 L1500 508 H1600 V640Z',fr_)
        # Saint Sophia Cathedral: onion dome, drum, four tent roofs, all one shape
        cross=lambda x,y,z:path(rect(x-3.4*z,y-34*z,x+3.4*z,y),k)+path(rect(x-11*z,y-25*z,x+11*z,y-19*z),k)+path(rect(x-7*z,y-12*z,x+7*z,y-7*z),k)
        c=path(f'M{X} 88 C{X+10} 116 {X+34} 126 {X+72} 156 C{X+120} 196 {X+112} 254 {X+78} 282 H{X-78} C{X-112} 254 {X-120} 196 {X-72} 156 C{X-34} 126 {X-10} 116 {X} 88Z',k)+cross(X,92,1.3)
        c+=path(rect(X-86,278,X+86,296),k)+path(P((X-76,294),(X+76,294),(X+82,392),(X-82,392)),k)+path(rect(X-96,388,X+96,404),k)
        for f in(-1,1):
            x=X+f*166;c+=path(f'M{x} 300 C{x+5} 314 {x+21} 320 {x+20} 338 C{x+19} 350 {x+12} 354 {x+12} 358 H{x-12} C{x-12} 354 {x-19} 350 {x-20} 338 C{x-21} 320 {x-5} 314 {x} 300Z',k)+cross(x,304,.8)+path(P((x-12,354),(x+12,354),(x+44,452),(x-44,452)),k)+path(rect(x-36,448,x+36,640),k)
            x=X+f*258;c+=path(P((x-34,520),(x,470),(x+34,520)),k)+path(rect(x-30,516,x+30,640),k)
        c+=path(P((X-136,640),(X-136,440),(X-64,400),(X+64,400),(X+136,440),(X+136,640)),k)+path(P((X-70,470),(X,404),(X+70,470)),k)+path(rect(X-290,604,X+290,640),k)
        ar=lambda x,t_,w,bt,f_:path(arch(x,w,t_,bt),f_)
        c+=''.join(ar(X+j*32,324,9,378,p) for j in(-2,-1,0,1,2))+ar(X,560,28,640,rd)+''.join(ar(X+j*78,520,13,590,p) for j in(-1,1))+f'<circle cx="{X}" cy="470" r="19" fill="{p}"/>'+''.join(ar(X+f*166,492,9,540,p) for f in(-1,1))
        o+=c+path(rect(0,636,1600,800),k)
        # the wet square gives it back
        for y,w,cl in((662,236,p),(682,196,p),(702,214,p),(722,140,p),(742,150,p),(762,84,p),(778,48,p)):o+=dash(X,y,w*2,cl,7)
        for x,y,w,cl in((240,684,210,we),(470,736,170,we),(120,752,130,we),(1480,690,160,we),(1500,752,140,we),(640,704,120,we)):o+=dash(x,y,w,cl,8)
        # a few early snowflakes, as on the medal
        for x,y,r in((560,372,30),(300,352,22),(1480,150,30),(700,210,20)):o+=''.join(path(ribbon(np.array([[x-r*math.cos(a_),y-r*math.sin(a_)],[x+r*math.cos(a_),y+r*math.sin(a_)]]),np.array([6,6])),p) for a_ in(.52,1.57,2.62))
        return o
elif state=='hefei17': # flat cut-paper shapes as in the Minnesota poster: no outlines, four colours (user 2027-01-01: the last ones were too cartoonish)
    BG,INK,PALE=(226,168,66),(28,40,48),(250,240,216);RED,FAR=(200,52,38),(206,138,46);b,k,p,rd,fr=map(h,(BG,INK,PALE,RED,FAR))
    TITLE=('安徽',(54,54,490,290),INK,26);CITY,YEAR,NO=('合肥',(552,814,982,964),90),'2017','半马|21K'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        SX,SY=1160,322;o=''
        # the crayfish itself, all red, no disc behind it
        q=''
        for f in(-1,1):
            q+=rb([(f*14,-120),(f*40,-176),(f*34,-236),(f*6,-282)],6,2,b)
            for a_,c_,e_ in((-22,-44,-4),(4,0,46),(28,40,92)):q+=rb([(f*44,a_),(f*104,c_),(f*138,e_)],13,4,b)
            q+=rb([(f*40,-62),(f*96,-78),(f*112,-136)],26,20,b)
            q+=f'<g transform="translate({f*114} -136) rotate({f*6}) scale({f} 1)"><path d="M-12 12 C-52 -14 -54 -74 -22 -122 C-16 -92 -8 -72 4 -52 C12 -76 22 -92 42 -106 C62 -62 52 -10 12 12Z" fill="{b}"/></g>'
        q+=f'<path d="M0 -142 C18 -126 30 -110 40 -92 C60 -62 62 -12 50 26 C40 44 20 50 0 50 C-20 50 -40 44 -50 26 C-62 -12 -60 -62 -40 -92 C-30 -110 -18 -126 0 -142Z" fill="{b}"/>'
        for n in range(5):
            w=46-n*5;y=57+n*23;q+=f'<path d="M{-w} {y} C{-w*.5} {y+5} {w*.5} {y+5} {w} {y} L{w-4} {y+17} C{w*.5} {y+22} {-w*.5} {y+22} {-w+4} {y+17}Z" fill="{b}"/>'
        for a_ in(-62,-31,0,31,62):q+=f'<path transform="translate(0 172) rotate({a_})" d="M-8 4 C-22 24 -20 50 0 58 C20 50 22 24 8 4Z" fill="{b}"/>'
        o+=f'<g transform="translate({SX} {SY+10}) rotate(14) scale(1.06)">{sil(q,rd)}</g>'
        o+=path('M0 800 V566 C180 500 340 486 520 540 C700 590 880 606 1040 570 C1220 528 1420 510 1600 560 V800Z',fr)
        # a low row of Huizhou houses on the lake, white walls and black stepped gables, and the same walls faintly in the water
        L=662
        def house(x,w,hh,win=()):
            xs=(0,.22,.40,.60,.78,1);up_=(0,26,52,26,0);g=[(x,L),(x,L-hh)];r=''
            for n in range(5):
                u=L-hh-up_[n];a_,c_=x+xs[n]*w,x+xs[n+1]*w;g+=[(a_,u),(c_,u)];r+=path(P((a_-11,u-9),(c_+11,u-9),(c_+5,u+5),(a_-5,u+5)),k)
            g+=[(x+w,L)];return path(P(*g),p)+r+''.join(path(rect(x+f*w-8,L-v*hh-12,x+f*w+8,L-v*hh+12),k) for f,v in win)
        H_=[(64,150,84,()),(214,186,128,((.3,.72),(.7,.72))),(400,140,70,()),(560,170,104,((.5,.66),)),(1290,150,76,()),(1440,190,118,((.34,.7),))]
        o+=''.join(house(*q_) for q_ in H_)+path(rect(0,L,1600,800),k)
        for x,w,hh,_w in H_:
            for n,(y,s_) in enumerate(((680,.86),(698,.62),(716,.36))):o+=path(ribbon(np.array([[x+w/2-w*s_/2,y],[x+w/2,y+2],[x+w/2+w*s_/2,y]]),np.array([3,7-n,3])),p)
        for y,w in((682,330),(702,236),(722,150),(742,70)):o+=path(ribbon(np.array([[SX-w/2,y],[SX,y+2],[SX+w/2,y]]),np.array([3,8,3])),rd)
        return o
elif state=='ordos17':
    BG,INK,PALE=(44,40,92),(20,20,46),(252,236,208);SUN,DUSK,PLUM=(240,142,56),(196,82,72),(112,58,98);b,k,p,s_,d_,pl=map(h,(BG,INK,PALE,SUN,DUSK,PLUM))
    TITLE=('内蒙古',(54,54,652,268),PALE,26);CITY,YEAR,NO=('鄂尔多斯',(452,826,1084,954),70),'2017','RUNCN 2'
    PANELS=[(INK,PALE),(SUN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # from daylight into the dark: four flat bands of sky, a thin moon, one camel train on the ridge
        o=path('M0 800 V356 C300 330 620 372 900 344 C1180 318 1400 350 1600 330 V800Z',pl)+path('M0 800 V442 C260 462 560 424 860 444 C1160 464 1380 420 1600 438 V800Z',d_)+path('M0 800 V522 C300 500 620 534 920 516 C1200 500 1400 526 1600 512 V800Z',s_)
        o+=path('M1330 84 A92 92 0 1 0 1400 236 A76 76 0 1 1 1330 84Z',p)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p}"/>' for x,y,r in((790,110,5),(930,214,4),(1080,92,6),(1180,250,4),(1500,150,5),(1540,286,4),(520,310,4)))
        def camel(cx,cy,z):
            L=[[(-52,-6),(-62,42),(-54,94)],[(-28,0),(-24,46),(-36,94)],[(48,-4),(58,42),(48,94)],[(30,0),(26,48),(34,94)]]
            q=''.join(rbn(l,26,11,k) for l in L)+rbn([(-70,-28),(-88,-4),(-84,24)],9,6,k)
            q+=path('M-76 4 C-88 -36 -72 -50 -56 -56 C-50 -102 -20 -106 -10 -62 C-4 -56 6 -56 12 -64 C20 -110 50 -102 56 -58 C70 -52 82 -46 92 -62 C104 -84 102 -110 108 -132 C114 -148 132 -150 146 -142 C160 -138 168 -126 162 -118 C150 -112 138 -116 132 -110 C130 -78 128 -36 104 -10 C84 12 60 22 0 22 C-40 22 -70 20 -76 4Z',k)+rbn([(108,-138),(102,-152)],9,5,k)
            return f'<g transform="translate({cx} {cy}) scale({z})">{q}</g>'
        for x,y,z in((560,576,.72),(770,568,.74),(985,556,.76),(1205,538,.78)):o+=camel(x,y,z)
        o+=path('M0 800 V700 C180 690 330 656 520 644 C760 630 940 636 1120 616 C1300 596 1420 560 1600 486 V800Z',k)
        return o+rbn([(0,742),(260,716),(520,726),(760,770)],3,7,pl)+rbn([(1010,790),(1180,716),(1380,672),(1600,640)],7,3,pl)
elif state=='guangan':
    BG,INK,PALE=(178,50,44),(30,26,32),(246,234,208);FAR,GOLD=(148,36,38),(226,170,74);b,k,p,f_,g=map(h,(BG,INK,PALE,FAR,GOLD))
    TITLE=('四川',(48,52,470,308),PALE,20);CITY,YEAR,NO=('广安',(552,814,982,964),90),'2017','RUNCN 4'
    PANELS=[(INK,PALE),(GOLD,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # a black cat and a white cat seen from behind, looking at the hills
        o=path('M0 800 V560 C170 470 300 440 440 500 C560 552 660 540 800 470 C960 392 1090 430 1230 500 C1370 566 1480 500 1600 440 V800Z',f_)
        def cat(x,c,s,z=1):
            q=path('M-96 330 C-128 236 -96 128 -52 84 C-76 52 -80 10 -72 -44 C-60 -36 -44 -18 -34 -8 C-12 -16 12 -16 34 -8 C44 -18 60 -36 72 -44 C80 10 76 52 52 84 C96 128 128 236 96 330Z',c)
            q+=rbn([(70,312),(150,318),(196,262),(176,196),(190,150)],36,17,c)
            return f'<g transform="translate({x} 322) scale({s*z} {z})">{q}</g>'
        o+=cat(960,k,-1)+cat(1210,p,1)
        # tiled roof ridge
        o+=path(rect(0,646,1600,800),k)+''.join(path(f'M{x} 690 A26 26 0 0 0 {x+52} 690Z',f_) for x in range(-10,1600,68))
        return o
elif state=='yichang':
    BG,INK,PALE=(214,222,200),(16,50,60),(250,242,220);T1,T2,T3,RED=(150,184,170),(84,136,130),(38,90,94),(204,76,48);b,k,p,a1,a2,a3,rd=map(h,(BG,INK,PALE,T1,T2,T3,RED))
    TITLE=('湖北',(48,52,470,308),INK,20);CITY,YEAR,NO=('宜昌',(552,814,982,964),90),'2017','半马|21K'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # the gorge: cliffs one behind another, closing on the river, and one red sail
        o=path('M0 640 V500 C200 470 420 486 560 440 C660 410 720 470 800 560 L860 640Z',a1)+path('M1600 640 V190 C1500 150 1420 210 1340 196 C1250 180 1200 300 1130 330 C1040 368 1000 500 930 640Z',a1)
        o+=path('M0 680 V520 C90 480 200 520 310 506 C430 490 500 540 570 590 C620 626 660 650 700 680Z',a2)+path('M1600 680 V300 C1540 270 1480 330 1400 350 C1300 374 1280 480 1210 520 C1140 560 1110 620 1060 680Z',a2)
        o+=path(rect(0,664,1600,800),a3)+path('M0 740 V590 C80 560 170 590 250 620 C340 652 380 700 470 740Z',k)+path('M1600 740 V430 C1540 440 1500 520 1440 552 C1370 590 1350 690 1270 740Z',k)
        o+=path('M868 712 C900 742 1000 742 1040 708 C1000 716 920 718 868 712Z',k)+path('M948 702 V470 C1010 530 1046 610 1040 690Z',rd)+path('M934 702 V520 C896 580 880 640 882 694Z',rd)+path(rect(937,462,945,712),k)
        return o+''.join(dash(x,y,w,c) for x,y,w,c in((950,748,150,rd),(950,766,90,rd),(620,706,180,a1),(700,752,140,a1),(1180,760,150,a1),(330,770,180,a1)))
elif state=='changsha':
    BG,INK,PALE=(232,220,192),(32,52,56),(250,242,222);OR,WAT,LEAF=(232,118,36),(70,120,124),(62,112,74);b,k,p,o_,wa,lf=map(h,(BG,INK,PALE,OR,WAT,LEAF))
    TITLE=('湖南',(48,52,470,308),INK,20);CITY,YEAR,NO=('长沙',(552,814,982,964),90),'2017','RUNCN 5'
    PANELS=[(INK,PALE),(OR,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # an orange for a sun, going down behind Orange Island
        X=1060;o=f'<circle cx="{X}" cy="400" r="262" fill="{o_}"/>'+rbn([(X-4,152),(X+4,112),(X+26,78)],20,13,k)+path(f'M{X+14} 122 C{X+62} 44 {X+168} 30 {X+236} 66 C{X+190} 138 {X+92} 160 {X+14} 122Z',lf)
        o+=path(rect(0,628,1600,800),wa)
        o+=path('M330 664 C520 630 700 612 860 606 C1120 596 1340 606 1600 620 V664 C1400 690 620 694 330 664Z',k)
        for x,r in((640,26),(700,36),(770,30),(842,44),(925,34),(1000,48),(1090,38),(1170,50),(1262,36),(1340,46),(1428,34),(1506,44),(1588,36)):o+=f'<circle cx="{x}" cy="{612-r*.55}" r="{r}" fill="{k}"/>'
        for x,y,w,c in((1060,704,330,o_),(1060,724,240,o_),(1060,744,160,o_),(1060,764,80,o_),(240,690,200,p),(420,736,150,p),(150,764,120,p),(1440,744,150,p)):o+=dash(x,y,w,c,9)
        return o
elif state=='hongkong':
    BG,INK,PALE=(238,72,124),(28,24,62),(255,243,226);GOLD,TEAL,RED=(255,204,70),(18,150,166),(206,30,40);b,k,p,g_,tl,rd=map(h,(BG,INK,PALE,GOLD,TEAL,RED));far,hi,dk=h((176,44,118)),h((64,196,204)),h((140,18,40))
    TITLE=('香港',(48,52,470,308),PALE,20);CITY,YEAR,NO=('街马',(552,814,982,964),90),'2025','RUNCN 14'
    PANELS=[(GOLD,INK),(INK,GOLD),(TEAL,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=path('M740 640 C800 560 830 470 900 430 C940 400 960 300 1010 262 C1030 220 1070 150 1130 138 C1180 130 1200 166 1228 176 C1262 150 1310 156 1330 200 C1356 250 1420 262 1450 330 C1490 410 1560 440 1600 520 V640Z',g_)  # the Lion Rock behind the junk
        # the Peak behind, then the skyline
        o+=path('M0 640 V520 C120 470 200 420 330 430 C460 446 520 500 640 480 C780 440 860 430 980 470 C1120 520 1280 440 1420 450 C1500 456 1560 500 1600 520 V640Z',far)
        for x0,x1,y in((0,66,500),(74,140,452),(420,478,470),(486,560,420),(640,706,452),(712,760,506),(770,836,440),(1390,1446,470),(1454,1520,404),(1528,1600,486)):o+=path(rect(x0,y,x1,640),k)
        o+=path('M570 640 V400 L580 372 L590 350 L600 372 L614 350 L624 372 L632 400 V640Z',k)+path('M310 640 V430 L352 352 L396 430 V640Z',k)+ln((353,352),(353,310),7,k)+ln((312,636),(394,432),6,p)+ln((394,636),(312,432),6,p)
        for x,y in((20,530),(42,566),(90,486),(114,520),(92,560),(436,500),(456,540),(504,452),(532,486),(508,530),(590,430),(610,470),(592,520),(656,484),(684,520),(788,474),(812,510),(790,552),(1470,440),(1496,480),(1472,530),(1544,520),(1574,556),(1410,510)):o+=path(rect(x,y,x+13,y+17),g_)
        # the wheel by the harbour
        o+=f'<circle cx="222" cy="520" r="92" fill="none" stroke="{p}" stroke-width="13"/>'
        for a in range(0,180,30):
            c,s=92*np.cos(np.radians(a)),92*np.sin(np.radians(a));o+=ln((222-c,520-s),(222+c,520+s),5,p)
        for a in range(0,360,30):o+=f'<circle cx="{222+92*np.cos(np.radians(a)):.0f}" cy="{520+92*np.sin(np.radians(a)):.0f}" r="10" fill="{hi}"/>'
        o+=ln((222,520),(174,640),11,p)+ln((222,520),(270,640),11,p)
        # harbour
        o+=path(rect(0,630,1600,800),tl)
        # the junk: three battened sails on a dark hull
        def sail(x,y,q,z=1):
            s=f'M{x-60*q} {y} C{x+40*q} {y+14*q} {x+150*q} {y+70*q} {x+176*q} {y+190*q} C{x+190*q} {y+290*q} {x+176*q} {y+370*q} {x+140*q} {y+430*q} L{x-96*q} {y+430*q} C{x-60*q} {y+300*q} {x-44*q} {y+150*q} {x-60*q} {y}Z'
            u=path(s,rd)
            for v,l,w in((84,-50,118),(162,-50,160),(240,-58,180),(318,-68,180)):u+=ln((x+l*q,y+v*q+10*q),(x+w*q,y+v*q-8*q),max(6,10*q),dk)
            return u
        o+=ln((1120,70),(1120,640),14,k)+ln((910,250),(896,640),11,k)+ln((1372,300),(1384,640),10,k)
        o+=sail(1100,112,1.08)+sail(912,268,.68)+sail(1366,320,.56)
        o+=path(P((1120,70),(1190,92),(1120,112)),p)
        o+=path('M800 560 C830 604 880 616 960 620 H1380 C1430 616 1460 590 1480 540 L1528 544 C1520 630 1480 690 1430 716 H930 C860 696 810 640 800 560Z',k)+path('M846 640 C880 654 920 656 960 656 H1390 C1440 652 1470 636 1490 620 L1482 640 C1460 664 1430 674 1390 676 H960 C910 674 870 664 846 640Z',g_)
        for x in range(980,1400,70):o+=f'<circle cx="{x}" cy="696" r="9" fill="{g_}"/>'
        for x in(1010,1180,1330):o+=path(f'M{x-17} 578 C{x-26} 592 {x-26} 606 {x-17} 618 H{x+17} C{x+26} 606 {x+26} 592 {x+17} 578Z',g_)
        # reflections
        o+=path('M900 716 H1450 L1420 734 H1300 L1280 752 H1060 L1040 734 H930Z',h((10,92,112)))
        for x0,x1,y,f in((40,210,672,hi),(300,470,700,hi),(120,300,736,hi),(540,720,668,hi),(620,800,722,hi),(430,560,760,hi),(1010,1180,756,rd),(1220,1360,770,rd),(1500,1580,692,hi),(1470,1560,750,hi),(820,960,764,hi)):o+=ln((x0,y),(x1,y),8,f)
        return o
elif state=='guilin':
    BG,INK,PALE=(232,82,54),(14,44,54),(255,244,218);GOLD,TEAL,LEAF=(255,206,58),(22,120,118),(52,140,92);b,k,p,g_,tl,lf=map(h,(BG,INK,PALE,GOLD,TEAL,LEAF));w1,w2,far,mid=h((30,138,138)),h((130,204,190)),h((242,138,92)),h((176,66,62))
    TITLE=('广西',(48,52,470,308),PALE,20);CITY,YEAR,NO=('桂林',(552,814,982,964),90),'2025','RUNCN 13'
    PANELS=[(GOLD,INK),(INK,GOLD),(TEAL,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=path('M420 660 C500 620 520 470 548 330 C560 250 590 196 630 190 C676 196 690 270 704 340 C726 300 744 262 776 262 C822 270 836 400 860 660Z',g_)+''.join(path(ribbon(np.array([[a,y],[c,y]],float),np.full(2,12)),b) for a,c,y in((440,640,420),(620,900,486)))  # a tall pair of karst peaks with mist across them
        # karst peaks, two layers, each one standing up out of the ground
        o+=path('M0 660 V560 C40 520 50 430 96 420 C150 426 150 530 196 560 C226 500 236 400 290 392 C352 400 350 520 400 556 C436 520 452 470 500 466 C556 474 556 560 600 590 C650 560 664 500 712 496 C764 504 770 590 830 610 V660Z',far)
        o+=path('M0 660 V610 C30 590 60 520 110 516 C166 524 166 600 220 618 C262 590 284 530 334 528 C390 536 392 604 440 624 C500 600 530 560 580 560 C636 568 650 620 720 640 V660Z',mid)
        # river
        o+=path(rect(0,648,1600,800),w1)
        # the elephant: back, head, round arch, trunk in the water
        o+=path('M800 690 C796 620 790 560 800 500 C806 440 826 400 872 372 C900 312 960 268 1040 262 C1110 196 1230 176 1330 208 C1440 222 1530 290 1560 400 C1580 480 1590 590 1600 620 V690 H1040 C1052 600 1040 520 970 514 C904 520 888 600 896 690Z',k)
        # tree cover on top
        o+=path('M822 440 C820 392 846 380 872 372 C900 312 960 268 1040 262 C1110 196 1230 176 1330 208 C1440 222 1530 290 1560 400 C1540 440 1500 400 1470 430 C1430 460 1400 400 1360 424 C1310 452 1290 380 1240 404 C1190 430 1170 372 1120 400 C1080 426 1050 372 1010 396 C970 420 950 392 920 420 C890 448 850 430 822 440Z',lf)
        for x,y,c in((900,362,tl),(1000,300,tl),(1150,240,tl),(1290,226,tl),(1420,262,tl),(1510,344,tl),(1080,330,tl),(1230,312,tl),(1370,336,tl)):o+=path(f'M{x-44} {y+20} C{x-40} {y-16} {x-10} {y-22} {x} {y-18} C{x+24} {y-24} {x+46} {y} {x+46} {y+20} C{x+20} {y+8} {x-16} {y+8} {x-44} {y+20}Z',c)
        # rock cracks 
        for q in(((1100,470),(1086,540),(1104,610)),((1190,450),(1206,530),(1186,640)),((1300,470),(1288,560),(1310,650)),((1420,460),(1436,560),(1420,640)),((1520,470),(1530,560),(1524,640))):
            o+=path(ribbon(spline(list(q)),np.linspace(9,3,len(spline(list(q))))),tl)
        # the small pagoda on its back
        o+=path(rect(1254,118,1290,196),p)+path(P((1236,196),(1308,196),(1298,180),(1246,180)),k)+path(P((1240,156),(1304,156),(1294,142),(1250,142)),k)+path(P((1244,120),(1300,120),(1272,82)),k)
        # reflection, ripples
        o+=path('M800 690 H896 C900 740 890 770 876 782 H826 C812 760 802 730 800 690Z',h((12,70,78)))+path('M1040 690 H1600 V782 H1080 C1056 760 1044 730 1040 690Z',h((12,70,78)))
        for x0,x1,y in((60,240,690),(330,470,706),(560,760,684),(120,300,752),(910,1030,706),(930,1010,742),(1120,1300,716),(1380,1560,734),(1180,1290,764),(640,770,760)):o+=ln((x0,y),(x1,y),7,w2)
        # a bamboo raft with two cormorants, nobody on it
        for j in range(4):o+=path(f'M{250+j*5} {724-j*9} C{300} {730-j*9} {520} {730-j*9} {590-j*4} {712-j*9} L{592-j*4} {705-j*9} C{520} {722-j*9} {300} {722-j*9} {250+j*5} {716-j*9}Z',k if j%2 else g_)
        for x in(330,420,510):o+=path(rect(x,692,x+9,732),k)
        for x,s in((350,-1),(480,1)):
            f=lambda *q:P(*[(x+s*u,v) for u,v in q])
            o+=path(f'M{x-s*26} 694 C{x-s*22} 650 {x-s*4} 634 {x+s*6} 628 C{x+s*12} 606 {x-s*2} 590 {x+s*10} 574 C{x+s*22} 562 {x+s*36} 572 {x+s*32} 586 C{x+s*20} 596 {x+s*32} 616 {x+s*26} 642 C{x+s*22} 674 {x+s*4} 692 {x-s*26} 694Z',k)+path(f((30,574),(62,584),(30,590)),g_)
        o+=path(rect(552,640,600,700),b)+path(rect(546,634,606,648),k)
        return o
elif state=='xiangyang':
    BG,INK,PALE=(54,160,112),(18,38,40),(255,246,226);RED,GOLD,DK=(212,40,46),(252,202,48),(26,100,76);b,k,p,r_,g_,dk=map(h,(BG,INK,PALE,RED,GOLD,DK));mt,wl,w2,sk=h((38,130,94)),h((70,92,96)),h((104,130,130)),h((18,38,40))
    TITLE=('湖北',(48,52,470,308),PALE,20);CITY,YEAR,NO=('襄阳',(552,814,982,964),90),'2025','RUNCN 8'
    PANELS=[(RED,PALE),(INK,GOLD),(GOLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=path('M700 610 C640 420 760 170 1010 92 C1180 40 1380 46 1500 96 C1370 84 1210 100 1080 156 C880 240 790 420 830 610Z',g_)+path('M900 600 C880 470 930 330 1040 250 C960 350 930 470 950 600Z',p)  # the sweep of the sword
        o+=path('M0 560 C120 470 220 500 320 540 C460 440 560 470 700 560 C860 480 980 520 1120 560 C1300 470 1420 480 1600 540 V800 H0Z',mt)+path('M0 620 C200 570 380 600 560 620 C800 570 1100 600 1600 600 V800 H0Z',dk)
        # the gate tower far left on the wall
        o+=path(rect(150,520,470,610),r_)+''.join(path(rect(x,530,x+34,610),k) for x in(176,232,294,352,410))+path('M96 520 C150 506 180 470 200 440 H420 C440 470 470 506 524 520Z',k)+path(rect(210,392,410,442),r_)+path('M150 396 C200 384 226 350 240 326 H380 C394 350 420 384 470 396Z',k)+path(rect(232,318,388,330),g_)
        # city wall with battlements
        o+=path(rect(0,640,1600,800),wl)+''.join(path(rect(x,600,x+62,650),wl) for x in range(-20,1600,104))+path(rect(0,650,1600,660),w2)
        for j,y in enumerate(range(676,800,34)):
            o+=path(rect(0,y+28,1600,y+32),k,'opacity=".35"')+''.join(path(rect(x,y-2,x+4,y+30),k,'opacity=".35"') for x in range(20+(j%2)*46,1600,92))
        for x in(560,700):o+=path(rect(x,430,x+9,640),k)+path(P((x+9,436),(x+104,450),(x+70,478),(x+104,508),(x+9,512)),r_)
        # the swordsman on his red box
        X=1130;o+=path(rect(X-120,596,X+120,700),r_)+path(rect(X-120,596,X+120,612),p)
        o+=path(f'M{X-30} 300 C{X-150} 330 {X-270} 440 {X-360} 420 C{X-320} 500 {X-240} 560 {X-120} 590 L{X+40} 590 L{X+60} 320Z',r_)+path(f'M{X-60} 360 C{X-120} 420 {X-190} 480 {X-250} 486 C{X-190} 530 {X-130} 560 {X-80} 576Z',h((156,26,36)))
        o+=path(P((X-62,330),(X+66,330),(X+88,590),(X+18,590),(X+4,500),(X-16,590),(X-84,590)),k)+path(rect(X-64,442,X+72,470),g_)+path(P((X-18,330),(X+4,400),(X+26,330)),p)
        o+=path(rect(X-88,584,X-10,602),k)+path(rect(X+14,584,X+96,602),k)
        o+=f'<rect x="{X-50}" y="196" width="104" height="116" rx="26" fill="{sk}"/>'+path(rect(X-52,268,X+56,322),r_)
        for x in(X-16,X+30):o+=f'<rect x="{x-11}" y="238" width="22" height="9" rx="4" fill="{k}"/>'
        o+=path(f'M{X-176} 226 C{X-90} 196 {X-50} 150 {X} 118 C{X+50} 150 {X+96} 196 {X+182} 226 C{X+80} 250 {X-80} 250 {X-176} 226Z',k)+path(f'M{X-96} 196 C{X-40} 212 {X+44} 212 {X+100} 196 L{X+86} 184 C{X+40} 198 {X-36} 198 {X-82} 184Z',g_)
        # sword arm up to the right
        o+=rb([(X+50,350),(X+120,350),(X+178,286)],44,34,k)+ln((X+176,294),(X+352,92),17,p)+ln((X+182,292),(X+352,98),4,w2)+ln((X+160,256),(X+212,304),13,g_)+f'<circle cx="{X+182}" cy="284" r="21" fill="{sk}"/>'+ln((X+150,322),(X+172,298),12,r_)
        o+=rb([(X-50,350),(X-104,400),(X-66,446)],42,34,k)+f'<circle cx="{X-58}" cy="448" r="19" fill="{sk}"/>'
        return o
elif state=='harbin26':
    BG,INK,PALE=(122,84,190),(30,24,62),(255,248,236);RED,ORA,ICE=(206,44,48),(250,150,50),(176,222,246);b,k,p,r_,o_,ic=map(h,(BG,INK,PALE,RED,ORA,ICE));riv,lil,gr,sk2,br=h((64,46,128)),h((206,178,244)),h((66,140,110)),h((150,112,216)),h((150,84,40))
    TITLE=('黑龙江',(54,54,620,270),PALE,20);CITY,YEAR,NO=('哈尔滨',(440,814,1094,964),80),'2026','RUNCN 3'
    PANELS=[(RED,PALE),(INK,PALE),(ORA,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # far city and the river
        o=''.join(path(rect(x,y,x+w,620),sk2) for x,y,w in((0,470,70),(80,420,60),(150,500,80),(240,440,54),(640,460,70),(720,400,56),(790,490,90)))
        # the snowflake wheel
        X,Y,R=1310,322,236
        o+=path(P((X-22,Y),(X+22,Y),(X+150,640),(X+104,640),(X,Y+70),(X-104,640),(X-150,640)),lil)
        o+=f'<circle cx="{X}" cy="{Y}" r="{R}" fill="none" stroke="{p}" stroke-width="18"/><circle cx="{X}" cy="{Y}" r="{R-28}" fill="none" stroke="{p}" stroke-width="5"/>'
        for i in range(6):
            a=i*math.pi/3+.26;u=lambda q_,t=0:(X+q_*math.sin(a)+t*math.cos(a),Y-q_*math.cos(a)+t*math.sin(a))
            o+=ln((X,Y),u(R-30),18,ic)
            for q_,l in((92,46),(146,40)):
                for s in(-1,1):o+=ln(u(q_),u(q_+l,s*l),13,ic)
        o+=f'<circle cx="{X}" cy="{Y}" r="26" fill="{p}"/>'
        for i in range(18):a=i*math.pi/9;o+=f'<rect x="{X+(R+8)*math.sin(a)-13:.0f}" y="{Y-(R+8)*math.cos(a)-12:.0f}" width="26" height="24" rx="7" fill="{(r_,o_)[i%2]}"/>'
        # opera house on the far bank
        o+=path('M0 640 C60 560 120 440 270 404 C420 370 520 470 600 560 C640 604 690 626 740 640Z',p)+path('M120 640 C170 540 250 480 340 490 C430 500 500 560 560 640Z',lil)+path('M210 640 C250 570 300 540 360 548 C420 556 450 590 480 640Z',p)+path('M0 640 C20 590 50 560 90 540 L60 640Z',ic)
        o+=path(rect(0,632,1600,800),riv)+''.join(path(rect(x,y,x+w,y+7),sk2) for x,y,w in((60,690,150),(330,742,120),(520,676,90),(980,752,170),(1260,770,120)))
        # old iron bridge
        T=560;B=640;o+=path(rect(900,T,1600,T+14),k)+path(rect(900,B-10,1600,B+10),k)
        for x in range(900,1600,100):o+=ln((x,B),(x+50,T+6),12,k)+ln((x+50,T+6),(x+100,B),12,k)+f'<circle cx="{x+50}" cy="{B}" r="7" fill="{o_}"/>'
        for x in(1060,1300,1540):o+=path(P((x-34,B+10),(x+34,B+10),(x+46,800),(x-46,800)),o_)+path(rect(x-46,B+10,x+46,B+28),p)
        return o
elif state=='xining': # flat silhouettes like the Hefei and Ordos posters (user 2027-01-02: the last one still looked like a comic)
    BG,INK,PALE=(168,198,190),(18,42,52),(255,249,234);RED,LAKE,FAR=(206,70,44),(34,104,116),(104,150,150);b,k,p,r_,l_,f_=map(h,(BG,INK,PALE,RED,LAKE,FAR))
    TITLE=('青海',(54,54,470,290),INK,26);CITY,YEAR,NO=('西宁',(520,814,1014,964),110),'2026','RUNCN 17'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # a yak on the shore of Qinghai Lake, in front of a low sun
        SX,SY,L=1130,330,560
        o=path('M560 800 V470 L700 360 L770 396 L930 210 L1010 290 L1110 130 L1236 300 L1310 246 L1450 400 L1520 360 L1600 430 V800Z',h((126,166,166)))+''.join(path(P(*q),p) for q in(((1110,130),(1180,225),(1142,214),(1116,262),(1086,222),(1046,232)),((930,210),(976,256),(944,262),(920,290),(890,256)),((1310,246),(1358,300),(1322,296),(1296,322),(1274,272))))  # the snow peaks
        o+=path('M0 800 V476 C120 452 210 420 330 436 C450 452 520 492 660 500 C820 510 960 520 1120 508 C1290 494 1400 440 1600 452 V800Z',f_)+path(rect(0,L-34,1600,L+4),h((244,192,50)))+path(rect(0,L,1600,800),l_)
        o+=''.join(dash(x,y,w,p,7) for x,y,w in((200,590,230),(470,616,150),(300,646,110)))
        o+=path('M0 800 V742 C260 744 480 716 700 690 C900 668 1100 660 1280 664 C1420 668 1520 650 1600 636 V800Z',k)
        y_=''.join(rbn(q,30,w,k) for q,w in(([(-112,-80),(-116,-34),(-112,4)],22),([(-62,-80),(-62,-34),(-70,4)],22),([(112,-80),(122,-36),(114,4)],22),([(160,-80),(168,-36),(172,4)],22)))
        y_+=path('M196 -222 C150 -246 70 -236 6 -246 C-40 -254 -66 -292 -108 -292 C-150 -290 -178 -256 -206 -236 C-236 -218 -250 -182 -268 -150 C-278 -128 -268 -112 -248 -112 C-234 -112 -226 -122 -212 -124 C-204 -104 -196 -92 -186 -78 C-182 -96 -176 -104 -168 -108 L-160 -44 L-142 -62 L-128 -30 L-108 -54 L-88 -26 L-66 -52 L-40 -24 L-16 -50 L12 -24 L36 -50 L62 -26 L88 -52 L112 -28 L132 -54 L156 -32 L172 -62 L190 -44 C204 -90 222 -130 218 -176 C216 -198 210 -212 196 -222Z',k)
        y_+=path('M196 -218 C232 -214 244 -176 246 -132 C250 -100 262 -74 252 -40 L240 -58 L230 -28 L218 -56 L206 -40 C202 -80 214 -120 208 -160Z',k)
        y_+=rbn([(-216,-226),(-252,-236),(-276,-268),(-268,-312)],20,4,k)+rbn([(-200,-236),(-214,-266),(-206,-302),(-182,-326)],18,4,k)
        return o+f'<g transform="translate(1150 668) scale(1.16)">{y_}</g>'
elif state=='lhasa': # flat silhouettes like the Hefei and Minnesota posters (user 2027-01-02: the last one still looked like a comic)
    BG,INK,PALE=(36,70,104),(16,26,44),(255,250,236);GLD,MAR,FAR=(232,172,70),(132,36,38),(64,102,134);b,k,p,u,mr,f_=map(h,(BG,INK,PALE,GLD,MAR,FAR))
    TITLE=('西藏',(54,54,470,290),PALE,26);CITY,YEAR,NO=('拉萨',(520,814,1014,964),110),'2026','RUNCN 16'
    PANELS=[(INK,PALE),(MAR,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        # the Potala in front of a big sun: the city of sunlight
        o=path('M420 800 V440 L640 250 L720 320 L860 120 L960 236 L1050 176 L1210 90 L1330 262 L1420 206 L1600 400 V800Z',h((92,134,162)))+''.join(path(P(*q),h((206,224,232))) for q in(((860,120),(930,201),(890,206),(858,262),(826,212),(788,222)),((1210,90),(1282,193),(1236,188),(1206,246),(1168,186),(1112,140)),((640,250),(690,294),(650,300),(620,330),(592,291)),((1420,206),(1474,264),(1430,262),(1404,290),(1376,233))))  # snow mountains; the gold is on the roofs
        o+=path('M0 800 V470 L170 372 L300 450 L452 356 L640 500 L800 540 H1260 L1400 420 L1490 470 L1600 380 V800Z',f_)
        w=lambda x0,x1,y0,y1,s,c:path(P((x0+s,y0),(x1-s,y0),(x1,y1),(x0,y1)),c)
        cap=lambda x0,x1,y:path(rect(x0-5,y-12,x1+5,y+3),u if y==238 else k)
        o+=w(560,780,452,690,18,p)+cap(578,762,452)+w(1300,1500,466,690,18,p)+cap(1318,1482,466)
        o+=w(740,930,392,690,18,p)+cap(758,912,392)+w(1150,1340,408,690,18,p)+cap(1168,1322,408)
        o+=w(880,1200,470,700,10,p)+w(896,1184,238,520,22,mr)+cap(918,1162,238)
        for x,z in((962,.8),(1040,1.15),(1118,.8)):o+=path(P((x-34*z,230),(x-40*z,210),(x-20*z,204),(x-12*z,230-50*z),(x+12*z,230-50*z),(x+20*z,204),(x+40*z,210),(x+34*z,230)),u)+path(P((x-4,232-50*z),(x+4,232-50*z),(x,230-74*z)),u)
        for xs,ys in(((622,672,722),(506,)),((796,846),(450,)),((1236,1286),(466,)),((1366,1414,1462),(520,))):o+=''.join(path(rect(x-7,y,x+7,y+34),k) for x in xs for y in ys)
        o+=''.join(path(rect(x-7,y,x+7,y+38),p) for x in(980,1040,1100) for y in(300,396))
        return o+path('M0 800 V724 C200 716 380 690 560 636 C700 596 840 570 1040 566 C1220 568 1380 600 1500 640 C1540 654 1570 668 1600 676 V800Z',k)
elif state=='chuxiong':
    BG,INK,PALE=(206,58,38),(44,20,30),(255,240,210);GLD,GRN,TEA=(252,190,48),(24,104,76),(40,178,160);b,k,p,u,g,tl=map(h,(BG,INK,PALE,GLD,GRN,TEA));d1,d2,or_,sl=h((160,36,34)),h((120,26,34)),h((240,120,36)),h((226,206,170))
    TITLE=('云南',(54,54,470,290),PALE,26);CITY,YEAR,NO=('楚雄',(520,814,1014,964),110),'2026','RUNCN 15'
    PANELS=[(GLD,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c)
        X,Y=1060,330;o=''
        # timber lattice roof
        o+=path(P((X-400,640),(X,410),(X+400,640)),k)
        for i in range(1,8): # two sets of beams, parallel to the roof edges
            x0=X-400+i*100;s_=(X+400-x0)/800
            for q in(-1,1):xa=X+q*(x0-X);o+=path(ribbon(np.array([[xa,640],[xa+q*400*s_,640-230*s_]],float),np.full(2,9)),or_)
        o+=rb([(X-410,646),(X-200,522),(X,406)],22,22,u)+rb([(X+410,646),(X+200,522),(X,406)],22,22,u)+path(rect(X-46,560,X+46,646),u)
        # the bird: wings up, feathers cut in steps
        for q in(-1,1):
            for tx_,ty in((176,262),(214,222),(236,176),(242,124),(226,74)):o+=rb([(X+q*14,372),(X+q*tx_*.56,(372+ty)/2+34),(X+q*tx_,ty)],30,20,u)
            for tx_,ty in((196,244),(226,200),(240,150),(236,98)):o+=rb([(X+q*70,338),(X+q*tx_*.62,(372+ty)/2+22),(X+q*tx_*.94,ty+12)],5,5,b)
        o+=path(f'M{X-34} 300 C{X-40} 250 {X-24} 214 {X+6} 210 C{X+30} 208 {X+44} 226 {X+66} 236 L{X+38} 250 C{X+40} 320 {X+34} 380 {X} 408 C{X-30} 380 {X-34} 340 {X-34} 300Z',u)+f'<circle cx="{X+20}" cy="232" r="6" fill="{k}"/>'
        # hills of the torch festival, a line of small fires climbing them
        o+=path('M0 800 V640 C160 560 320 560 480 620 C640 670 860 664 1060 650 C1260 636 1440 650 1600 610 V800Z',k)+''.join(path(f'M{x} {y} C{x-22} {y-16} {x-14} {y-42} {x} {y-62} C{x+14} {y-42} {x+22} {y-16} {x} {y}Z',u) for x,y in((60,612),(150,578),(240,566),(330,572),(420,596),(510,628),(600,654)))
        return o
elif state=='liupanshui':
    BG,INK,PALE=(20,104,112),(12,40,52),(236,246,240);FIR,GLD,GRN=(240,92,36),(252,196,60),(120,176,72);b,k,p,f,u,g=map(h,(BG,INK,PALE,FIR,GLD,GRN));m1,m2,m3,br=h((74,150,152)),h((38,126,124)),h((24,84,84)),h((170,92,40))
    TITLE=('贵州',(54,54,470,290),PALE,26);CITY,YEAR,NO=('六盘水',(480,814,1054,964),70),'2026','RUNCN 10'
    PANELS=[(GRN,INK),(INK,PALE),(FIR,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c)
        def peaks(xs,base,c): # karst hills: steep and round-topped
            return ''.join(path(f'M{x-w} {base} C{x-w*.72} {base-hh*.5} {x-w*.56} {base-hh} {x} {base-hh} C{x+w*.56} {base-hh} {x+w*.72} {base-hh*.5} {x+w} {base}Z',c) for x,w,hh in xs)
        cloud=lambda x,y,z,c:path(f'M{x-120*z} {y} C{x-150*z} {y} {x-150*z} {y-44*z} {x-112*z} {y-44*z} C{x-104*z} {y-92*z} {x-36*z} {y-98*z} {x-20*z} {y-64*z} C{x+16*z} {y-100*z} {x+84*z} {y-84*z} {x+84*z} {y-44*z} C{x+136*z} {y-52*z} {x+148*z} {y} {x+112*z} {y}Z',c)
        o=peaks([(90,150,220),(330,170,290),(560,130,200),(800,170,250),(1060,150,300),(1290,170,230),(1520,160,310)],660,m1)+path(rect(0,490,1600,662),m1)
        # the bridge: two towers, deck and cables, the left tower up in the clouds
        for X,T in((640,150),(1330,210)):
            o+=path(P((X-44,640),(X-24,T),(X-4,T),(X-16,640)),p)+path(P((X+44,640),(X+24,T),(X+4,T),(X+16,640)),p)+path(rect(X-28,T+70,X+28,T+86)+' '+rect(X-34,T+190,X+34,T+206)+' '+rect(X-24,T,X+24,T+14),p)
            for s_ in(-1,1):
                for i in range(1,8):o+=path(ribbon(np.array([[X+s_*12,T+18+i*9],[X+s_*i*42,452]],float),np.full(2,3.4)),p)
        o+=path(rect(0,452,1600,476),f)+''.join(path(P((x,476),(x+26,500),(x+52,476),(x+46,476),(x+26,492),(x+6,476)),f) for x in range(0,1600,52))
        o+=cloud(700,236,.95,p)+cloud(880,196,.7,h((206,228,224)))+cloud(1420,300,.9,p)+cloud(1130,160,.62,h((206,228,224)))
        o+=peaks([(200,210,250),(470,190,190),(980,230,180),(1480,210,240)],760,m2)+peaks([(40,180,170),(720,260,120),(1240,220,150)],800,m3)
        o+=f'<path d="M0 716 C300 660 700 690 900 712 C1200 742 1400 690 1600 704 V800 H0Z" fill="{g}"/>'
        keep_,o=o,''
        # one brown horse grazing on the grassland
        X,Y=470,640
        o+=rb([(X-88,Y-6),(X-124,Y+30),(X-116,Y+84)],26,10,u)+path(f'M{X-92} {Y-26} C{X-60} {Y-48} {X+40} {Y-42} {X+70} {Y-34} C{X+104} {Y-36} {X+134} {Y+10} {X+160} {Y+50} L{X+196} {Y+92} C{X+200} {Y+112} {X+176} {Y+118} {X+160} {Y+106} L{X+118} {Y+66} C{X+104} {Y+52} {X+92} {Y+40} {X+74} {Y+38} C{X+20} {Y+54} {X-50} {Y+52} {X-86} {Y+34} C{X-104} {Y+14} {X-104} {Y-10} {X-92} {Y-26}Z',br)
        o+=''.join(rb([(X+a_,Y+24),(X+b_,Y+72),(X+c_,Y+124)],24,13,br)+path(rect(X+c_-9,Y+116,X+c_+9,Y+128),k) for a_,b_,c_ in((-76,-88,-78),(-52,-46,-54),(48,42,46),(68,82,76)))
        o+=rb([(X+68,Y-36),(X+112,Y-16),(X+150,Y+40)],22,16,u)+path(P((X+146,Y+44),(X+150,Y+20),(X+164,Y+46)),br)+f'<circle cx="{X+166}" cy="{Y+70}" r="5" fill="{k}"/>'
        o=keep_+sil(o,k)
        # the torch of the Yi festival, with embroidered bands
        X=1010;fl=lambda x,y,z,c:path(f'M{x-50*z} {y} C{x-76*z} {y-70*z} {x-30*z} {y-96*z} {x-26*z} {y-150*z} C{x+4*z} {y-126*z} {x+12*z} {y-100*z} {x+14*z} {y-84*z} C{x+30*z} {y-96*z} {x+34*z} {y-112*z} {x+34*z} {y-122*z} C{x+74*z} {y-76*z} {x+62*z} {y-26*z} {x+48*z} {y}Z',c)
        o+=fl(X,546,1.75,f)+fl(X+4,546,1.02,u)+path(P((X-96,530),(X+96,530),(X+58,792),(X-58,792)),k)+path(rect(X-104,518,X+104,550),u)
        for y,w in((578,82),(646,72),(714,62)):
            o+=path(P((X-w,y),(X+w,y),(X+w-6,y+40),(X-w+6,y+40)),(f,p,f)[(y-578)//68])+''.join(path(P((X+v-11,y+20),(X+v,y+6),(X+v+11,y+20),(X+v,y+34)),(u,k,u)[(y-578)//68]) for v in range(-44,45,22))
        for x,y,q in((930,300,6),(1096,330,7),(1070,250,5),(960,236,5),(1120,420,5)):o+=f'<circle cx="{x}" cy="{y}" r="{q}" fill="{u}"/>'
        return o
elif state=='keene':
    BG,INK,PALE=(92,136,158),(26,34,46),(255,242,214);ORG,RED,GLD=(236,118,36),(206,46,48),(246,182,52);b,k,p,og,rd,g=map(h,(BG,INK,PALE,ORG,RED,GLD));bl,gr,st=h((40,92,176)),h((52,96,76)),h((168,180,186))
    TITLE=('新罕布什尔',(54,54,870,236),PALE,8);CITY,YEAR,NO=('基恩',(560,814,974,964),130),'2024','RUN50 22'
    PANELS=[(ORG,INK),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=path('M0 470 L210 330 L400 430 L620 290 L860 440 L1080 330 L1330 430 L1600 300 V700 H0Z',h((66,100,122)))
        # maples in rows
        R=np.random.default_rng(22)
        for y,z,n in((500,1.0,17),(566,1.25,13)):
            for i in range(n):
                x=(i+.5)*1600/n+R.uniform(-20,20);r=58*z+R.uniform(-8,10);o+=path(rect(x-5,y,x+5,y+90),h((96,62,44)))+f'<ellipse cx="{x:.0f}" cy="{y-10+R.uniform(-14,14):.0f}" rx="{r:.0f}" ry="{r*1.12:.0f}" fill="{[og,g,rd,gr,og,g][R.integers(6)]}"/>'
        o+=f'<path d="M0 610 C400 580 1200 580 1600 610 V800 H0Z" fill="{gr}"/>'
        # white church, its steeple well below the title
        o+='<g transform="translate(330 664) scale(.84) translate(-360 -660)">'+path(rect(250,470,470,660),p)+path(P((232,474),(488,474),(360,392)),k)+path(rect(322,330,398,420),p)+path(P((314,334),(406,334),(360,206)),k)+path(rect(354,176,366,216),p)+path(arch(360,20,560,660),k)+path(arch(288,13,540,606),b)+path(arch(432,13,540,606),b)+f'<circle cx="360" cy="376" r="15" fill="{b}"/></g>'
        # road
        o+=path(P((820,800),(1560,800),(1250,600),(1130,600)),h((70,76,90)))+''.join(path(P((1190-w,y),(1190+w,y),(1190+w*1.3,y+hh),(1190-w*1.3,y+hh)),g) for y,w,hh in((620,3,22),(662,5,32),(720,8,50)))
        # falling leaves
        for x,y,z,c in((560,330,15,og),(950,150,16,g),(1420,120,18,og),(1500,240,14,rd),(980,300,13,rd),(1380,330,14,g),(90,330,15,rd),(180,290,12,g)):o+=path(P(*[(x+(z if e%2==0 else z*.5)*np.cos(e*np.pi/5+x),y+(z if e%2==0 else z*.5)*np.sin(e*np.pi/5+x)) for e in range(10)]),c)
        return o
elif state=='baton-rouge':
    BG,INK,PALE=(96,64,154),(34,20,62),(255,246,220);GLD,ORG,LIM=(250,190,52),(240,126,36),(168,212,40);b,k,p,g,og,lm=map(h,(BG,INK,PALE,GLD,ORG,LIM));dk,wt,ms,bl=h((62,38,112)),h((58,120,132)),h((122,160,92)),h((44,120,216))
    TITLE=('路易斯安那',(54,54,870,236),GLD,8);CITY,YEAR,NO=('巴吞鲁日',(482,814,1052,964),44),'2025','RUN50 23'
    PANELS=[(GLD,INK),(INK,PALE),(LIM,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=f''+path('M0 560 C160 520 300 540 460 520 C640 540 820 510 1000 530 C1200 510 1400 540 1600 520 V640 H0Z',dk)
        o+=f'<path d="M0 600 H1600 V800 H0Z" fill="{wt}"/>'+''.join(path(wave(y,x0,x1,q,9),c) for y,x0,x1,q,c in((640,600,780,1,og),(672,630,750,2,og),(704,655,725,3,og),(770,40,240,4,p),(752,560,860,5,p),(660,20,120,2,p)))
        # the highway on its posts, with the white car
        o+=''.join(path(rect(x-9,560,x+9,700-(x-20)*.03),dk) for x in range(30,1600,118))+path(P((0,520),(1600,520),(1600,566),(0,566)),h((150,140,182)))+path(rect(0,512,1600,522),p)
        o+=path('M600 512 C602 486 622 482 640 480 L668 448 C690 440 744 440 764 450 L794 480 C824 484 834 492 834 512Z',p)+path('M662 480 L682 456 H712 V480Z M722 456 H754 L776 480 H722Z',dk)+''.join(f'<circle cx="{x}" cy="512" r="19" fill="{k}"/><circle cx="{x}" cy="512" r="8" fill="{p}"/>' for x in(650,784))
        # bald cypresses with hanging moss
        for x,z in((170,1.0),(430,.78)):
            y=760 if z==1 else 726;T=lambda a,c:(x+a*z,y+c*z)
            o+=path('M%d %d '%T(-74,0)+'C%d %d %d %d %d %d '%(*T(-34,-60),*T(-22,-150),*T(-15,-470))+'L%d %d '%T(15,-470)+'C%d %d %d %d %d %d '%(*T(22,-150),*T(34,-60),*T(74,0))+'L%d %d L%d %d L%d %d L%d %dZ'%(*T(36,-22),*T(14,4),*T(-12,-22),*T(-40,6)),h((120,84,66)))
            for a,c,w in((-1,-260,120),(1,-310,124),(-1,-370,100),(1,-420,84)):o+=rb([T(0,c),T(a*w*.5,c-18),T(a*w,c-8)],16*z,8*z,h((120,84,66)))
            for a,c,rx,ry in((-112,-280,74,28),(116,-330,78,28),(-92,-390,70,28),(78,-436,62,26),(0,-476,74,34)):
                X,Y=T(a,c);o+=f'<ellipse cx="{X:.0f}" cy="{Y:.0f}" rx="{rx*z:.0f}" ry="{ry*z:.0f}" fill="{h((62,128,84))}"/>'
                for i,l in((-2,50),(-1,82),(0,60),(1,92),(2,46)):o+=path(P((X+i*rx*.34*z-7*z,Y+8*z),(X+i*rx*.34*z+7*z,Y+8*z),(X+i*rx*.34*z,Y+(18+l)*z)),ms)
        # a brown pelican, the state bird, on a post in the swamp
        o+=path(rect(1180,610,1240,800),k)+path('M1060 250 C1100 190 1180 190 1200 250 C1216 304 1180 350 1190 396 C1250 372 1340 392 1420 470 C1470 520 1510 570 1560 590 L1480 600 L1510 632 L1420 616 C1360 640 1280 640 1230 616 L1226 626 H1196 L1190 590 C1130 550 1110 470 1136 400 C1150 360 1150 330 1130 310 C1100 318 1080 330 1060 352 L850 470 C840 470 838 460 846 452 L1040 262Z',p)+path('M846 462 L1052 300 C1076 292 1100 300 1126 312 C1100 372 1030 440 960 450 C920 456 880 462 846 462Z',g)
        return o
elif state=='roanoke':
    BG,INK,PALE=(250,178,92),(22,34,78),(255,248,228);B1,B2,B3,B4=(146,178,214),(92,138,196),(52,98,166),(32,66,124);RED,YLW=(228,72,58),(255,214,64);b,k,p,rd,y_=map(h,(BG,INK,PALE,RED,YLW));br,dbr=h((178,112,76)),h((132,78,56))
    TITLE=('弗吉尼亚',(54,54,750,250),INK,16);CITY,YEAR,NO=('罗阿诺克',(482,814,1052,964),44),'2025','RUN50 24'
    PANELS=[(B3,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        # the Roanoke Star, 27 metres high on Mill Mountain, and the trail that climbs to it (the goat went: too many animal posters, user 2027-01-02)
        ln=lambda a_,c,w,f_:path(ribbon(np.array([a_,c],float),np.full(2,w)),f_)
        o=path('M0 470 C120 410 220 450 330 420 C470 380 560 440 700 430 C860 400 960 440 1120 470 C1290 440 1440 400 1600 380 V800 H0Z',h(B1))+path('M0 560 C140 500 260 540 400 510 C520 480 640 520 800 560 C1000 520 1300 560 1600 500 V800 H0Z',h(B2))
        o+=path('M0 690 C260 680 480 690 660 660 C820 628 960 540 1120 528 C1280 530 1440 640 1600 690 V800 H0Z',h(B3))
        X,Y=1120,330
        for d in(-170,-85,0,85,170):o+=ln((X+d,Y-40),(X+d*1.06,600),9,k)
        for y in(430,490,550):o+=ln((X-178,y),(X+178,y),8,k)
        S_=lambda r_:P(*[(X+(r_ if e%2==0 else r_*.44)*math.sin(e*math.pi/5),Y-(r_ if e%2==0 else r_*.44)*math.cos(e*math.pi/5)) for e in range(10)])
        o+=''.join(path(S_(r_),c) for r_,c in((292,k),(262,p),(214,rd),(168,p),(122,rd),(78,y_)))
        o+=path('M0 800 V726 C300 700 560 720 760 690 C960 650 1060 604 1180 612 C1340 640 1460 720 1600 736 V800Z',h(B4))
        return o+rbn([(420,800),(640,752),(900,742),(1060,712),(960,684),(1010,656),(1120,620)],58,9,p)+''.join(path(P((x-(40-j*9)*z,y-j*30*z),(x+(40-j*9)*z,y-j*30*z),(x,y-(66+j*30)*z)),h((40,112,92))) for x,y,z in((90,730,1.1),(190,716,.8),(290,736,1),(1360,720,1),(1460,750,1.2),(1540,730,.8)) for j in range(3))
elif state=='fargo':
    BG,INK,PALE=(247,170,176),(46,30,66),(255,246,226);SIGN,CORN,CORN2,HUSK,HUSK2,RED=(20,138,166),(255,208,62),(238,172,34),(74,158,84),(40,116,72),(214,54,62);b,k,p,sg,c1,c2,g1,g2,rd=map(h,(BG,INK,PALE,SIGN,CORN,CORN2,HUSK,HUSK2,RED))
    TITLE=('北达科他',(54,54,750,250),INK,16);CITY,YEAR,NO=('法戈',(590,814,944,964),44),'2025','RUN50 25'
    PANELS=[(SIGN,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # small red sun of the hazy morning over very flat land
        o=f''+path(rect(0,560,1600,600),h((226,128,150)))+path('M0 590 C400 578 1100 584 1600 590 V800 H0Z',h((122,150,84)))
        for j,(x0,x1) in enumerate(((-900,-260),(-420,40),(60,300),(480,520),(760,960),(1180,1560),(1640,2300))):o+=path(P((560+(x0-560)*.16,596),(560+(x1-560)*.16,596),(x1,800),(x0,800)),h((88,122,70)))
        # wind turbines
        for x,y,z,t in((150,372,.9,36),(330,420,.72,48),(456,470,.5,85)):
            o+=path(P((x-5*z,y),(x+5*z,y),(x+10*z,594),(x-10*z,594)),p)
            for v in(0,120,240):
                a=math.radians(t+v);u=(math.sin(a),-math.cos(a));n=(-u[1],u[0]);o+=path(P((x+n[0]*4*z,y+n[1]*4*z),(x+u[0]*34*z+n[0]*13*z,y+u[1]*34*z+n[1]*13*z),(x+u[0]*132*z,y+u[1]*132*z),(x-n[0]*4*z,y-n[1]*4*z)),p)
            o+=f'<circle cx="{x}" cy="{y}" r="{11*z:.0f}" fill="{k}"/>'
        # one of them close by, as high as the sheet
        o+=path(P((1204,800),(1246,800),(1234,300),(1216,300)),p)
        for a in(12,132,252):o+=f'<g transform="translate(1225 300) rotate({a})">'+path('M-10 0 C-34 -60 -24 -190 2 -300 C16 -190 18 -60 10 0Z',p)+'</g>'
        o+=f'<circle cx="1225" cy="300" r="24" fill="{k}"/>'
        return o
elif state=='el-dorado':
    BG,INK,PALE=(146,212,188),(24,46,60),(255,245,216);GOLD,GOLD2,T1,T2,RED,GREEN=(246,190,52),(222,150,34),(82,88,128),(128,136,174),(218,54,46),(44,122,78);b,k,p,g1,g2,t1,t2,rd,gn=map(h,(BG,INK,PALE,GOLD,GOLD2,T1,T2,RED,GREEN))
    TITLE=('堪萨斯',(54,54,690,300),INK,16);CITY,YEAR,NO=('埃尔多拉多',(506,824,1028,954),40),'2025','RUN50 26'
    PANELS=[(RED,PALE),(INK,PALE),(GOLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # wheat to the horizon and one gravel road, dead straight
        o=path(rect(0,560,1600,800),g1)
        for x0,x1 in((-900,-640),(-420,-230),(-60,60),(700,900),(1080,1320),(1560,1900)):o+=path(P((430+(x0-430)*.10,562),(430+(x1-430)*.10,562),(x1,800),(x0,800)),g2)
        o+=path(P((418,560),(442,560),(690,800),(140,800)),p)
        rng=np.random.default_rng(26)
        for _ in range(95):
            t=rng.random()**.6;y=566+t*226;w=12+263*t;x=430-15*t+(rng.random()*2-1)*w*.92;z=1.5+6.5*t;o+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{z*1.5:.1f}" ry="{z:.1f}" fill="{t2 if rng.random()<.6 else t1}"/>'
        # twister: a stack of leaning bands, wide at the cloud and thin at the ground
        o+=path('M700 0 H1420 C1410 50 1330 62 1270 54 C1210 84 1120 82 1070 64 C1000 90 900 84 860 62 C800 74 710 54 700 0Z',t1)
        for i in range(11):
            u=i/10;y=78+u*480;w=236*(1-u)**1.25+20;x=1050-70*math.sin(u*3.4)-30*u;v=38-9*u
            o+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{v:.0f}" fill="{t2 if i%2 else t1}" transform="rotate(-5 {x:.0f} {y:.0f})"/>'
            if i<8:o+=path(ribbon(spline([(x-w*.62,y-v*.1),(x-w*.1,y+v*.38),(x+w*.55,y+v*.02)]),np.full(len(spline([(x-w*.62,y-v*.1),(x-w*.1,y+v*.38),(x+w*.55,y+v*.02)])),5)),p)
        o+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>' for x,y,a,c,f in((960,584,62,20,t2),(1040,590,70,22,t2),(1000,596,84,20,t1)))
        # state flower in front
        o+='<g transform="translate(-22 0)">'+rb([(1408,800),(1396,640),(1410,420)],26,20,gn)+path('M1400 700 C1330 610 1250 620 1214 668 C1270 730 1340 740 1400 700Z',gn)+path('M1408 660 C1460 570 1540 566 1586 606 C1550 680 1470 700 1408 660Z',h((66,152,92)))
        for n,R,f,tt in((18,188,g2,10),(18,172,g1,0)):
            for i in range(n):
                o+=f'<ellipse cx="1410" cy="{346-R*.62:.0f}" rx="27" ry="{R*.40:.0f}" fill="{f}" transform="rotate({tt+i*360/n:.1f} 1410 346)"/>'
        o+=f'<circle cx="1410" cy="346" r="92" fill="{k}"/>'
        for i in range(64):
            a=i*2.39996;R=10*i**.5;o+=f'<circle cx="{1410+R*math.cos(a):.0f}" cy="{346+R*math.sin(a):.0f}" r="4.2" fill="{g2}"/>'
        o+='</g>'
        return o
elif state=='mad-river':
    BG,INK,PALE=(204,218,96),(24,52,44),(255,248,224);RED,RED2,GOLD,PINE,MID,SKYC=(208,48,44),(150,30,38),(248,178,44),(28,104,66),(74,150,76),(62,160,190);b,k,p,rd,r2,gd,pn,md,sk=map(h,(BG,INK,PALE,RED,RED2,GOLD,PINE,MID,SKYC))
    TITLE=('佛蒙特',(54,54,690,300),INK,16);CITY,YEAR,NO=('疯河谷',(556,814,978,964),60),'2025','RUN50 27'
    PANELS=[(RED,PALE),(INK,PALE),(PINE,PALE)];BAND,LINE=INK,PALE
    def art():
        # the red barn with its three silos, the picture on the medal and the shirt; a covered bridge on the way (the rooster went: too many animal posters, user 2027-01-02)
        o=path('M0 430 C90 360 190 350 280 410 C380 340 500 330 620 430 C720 380 800 400 900 440 C1010 360 1140 350 1260 420 C1380 350 1500 370 1600 420 V800 H0Z',h((140,182,92)))+path('M0 540 C140 470 260 490 380 530 C520 470 680 490 820 540 C980 480 1180 490 1600 520 V800 H0Z',md)+path('M0 660 C300 620 700 640 1000 650 C1260 640 1440 640 1600 650 V800 H0Z',pn)
        for x,w,y in((1356,92,230),(1450,84,280),(1534,76,330)):o+=path(rect(x-w/2,y,x+w/2,690),p)+''.join(path(rect(x-w/2,v,x+w/2,v+6),h((190,186,170))) for v in range(y+50,680,62))+path(f'M{x-w/2-4} {y+4} C{x-w/2} {y-58} {x+w/2} {y-58} {x+w/2+4} {y+4}Z',h((70,84,92)))
        o+=path(P((800,690),(800,440),(862,330),(980,262),(1098,330),(1160,440),(1160,690)),rd)+path(P((1160,440),(1098,330),(980,262),(1180,262),(1300,330),(1330,440),(1330,470),(1160,470)),h((70,84,92)))+path(rect(1160,468,1330,690),r2)
        o+=path(ribbon(np.array([(786,452),(858,330),(980,258),(1102,330),(1174,452)],float),np.full(5,18)),p)
        o+=path(rect(900,520,1060,690),p)+path(rect(912,532,974,690)+' '+rect(986,532,1048,690),r2)+''.join(path(ribbon(np.array(q,float),np.full(2,9)),p) for q in(((914,534),(972,688)),((972,534),(914,688)),((988,534),(1046,688)),((1046,534),(988,688))))
        o+=path(rect(936,370,1024,450),p)+path(rect(946,380,1014,440),k)+''.join(path(rect(x,540,x+40,600),p) for x in(1190,1262))+path(rect(824,530,868,590)+' '+rect(1092,530,1136,590),p)
        o+=path('M180 800 C260 760 300 730 320 690 H480 C500 740 560 770 660 800Z',sk)+path(P((176,690),(176,566),(236,500),(296,566),(296,690)),r2)+path(P((296,566),(560,566),(560,690),(296,690)),rd)+path(P((222,486),(520,486),(586,576),(300,576)),h((70,84,92)))+path(arch(236,36,600,690),k)+''.join(path(rect(x,604,x+30,640),k) for x in(330,390,450,510))
        return o+''.join(path(P((x-a_*z,y-c*z),(x,y-(c+62)*z),(x+a_*z,y-c*z)),h((18,72,50))) for x,y,z in((70,720,1.2),(700,700,.9),(640,716,.7)) for a_,c in((40,0),(32,34),(24,68)))
elif state=='hatfield':
    BG,INK,PALE=(176,182,228),(32,28,58),(255,247,230);PIG,PIG2,GRN,MID,FAR,RIV,RED=(250,142,160),(222,92,122),(34,106,76),(86,150,104),(138,176,158),(70,164,150),(206,58,54);b,k,p,pg,p2,g1,g2,g3,rv,rd=map(h,(BG,INK,PALE,PIG,PIG2,GRN,MID,FAR,RIV,RED))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('威廉姆森',(480,814,1054,964),60),'2024','RUN50 1'
    PANELS=[(RED,PALE),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        # two cabins that cannot stand each other: one bank blue, one bank red, a swinging bridge between (pig and hats gone: too many animal posters, user 2027-01-02)
        R_=h((226,104,84));DR=h((150,40,52));DB=h((54,62,128));wd=h((112,66,42));o=path(P((800,0),(1600,0),(1600,800),(800,800)),R_)
        o+=path('M0 470 C150 380 300 400 440 460 C580 400 700 420 800 470 V800 H0Z',h((120,130,196)))+path('M800 470 C920 400 1060 410 1180 460 C1320 380 1460 390 1600 450 V800 H800Z',h((196,70,64)))
        o+=path('M0 600 C200 560 420 570 560 620 L610 800 H0Z',DB)+path('M1600 600 C1400 560 1180 570 1040 620 L990 800 H1600Z',DR)+path('M560 690 C700 676 900 676 1040 690 L990 800 H610Z',p)+''.join(dash(x,y,w,rv,7) for x,y,w in((720,716,150),(880,742,140),(760,772,170)))
        def cabin(x,d,c,l):
            q=path(rect(x-120,430,x+120,600),c)+path(P((x-156,440),(x-90,330),(x+90,330),(x+156,440)),k)+path(rect(x-d*78-20,280,x-d*78+20,350),k)+''.join(path(rect(x-120,y,x+120,y+5),k) for y in(470,502,534,566))
            return q+path(rect(x+d*58-30,478,x+d*58+30,540),l)+path(rect(x-d*44-30,478,x-d*44+30,600),k)+(rbn([(x-d*78,270),(x-d*96,220),(x-d*64,170),(x-d*90,116)],16,40,p) if d<0 else '')
        o+=cabin(300,1,wd,h((255,206,92)))+cabin(1300,-1,wd,h((255,206,92)))
        dk=spline([(560,612),(680,650),(800,662),(920,650),(1040,612)]);tp=spline([(560,452),(680,560),(800,590),(920,560),(1040,452)]);ln=lambda a,c,w,f_:path(ribbon(np.array([a,c],float),np.full(2,w)),f_)
        for i in range(8,len(dk)-4,11):j=int(i*len(tp)/len(dk));o+=ln(dk[i],tp[j],5,k)
        o+=path(ribbon(dk,np.full(len(dk),16)),k)+path(ribbon(tp,np.full(len(tp),7)),k)
        return o+''.join(ln((x+d,700),(x+d,430),16,k) for x in(560,1040) for d in(-16,16))+''.join(ln((x-30,470),(x+30,470),14,k) for x in(560,1040))
elif state=='derby21':
    BG,INK,PALE=(250,218,48),(28,40,98),(255,249,232);RED,BAY,DBAY,RIV,CITY1,CITY2=(214,62,50),(150,84,50),(112,58,36),(62,128,196),(150,160,150),(112,126,140);b,k,p,rd,by,db,rv,c1,c2=map(h,(BG,INK,PALE,RED,BAY,DBAY,RIV,CITY1,CITY2))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2021','RUN50 1'
    PANELS=[(RED,PALE),(INK,PALE),(RIV,PALE)];BAND,LINE=INK,PALE
    def art():
        # a silver julep cup of mint standing out in the rain, Derby day without the crowd (the horse went: too many animal posters, user 2027-01-02)
        sv=h((226,232,236));sh=h((168,182,200));gn,gd=h((36,140,84)),h((22,96,66));o=path(rect(0,676,1600,800),rv)
        for i,(x,y) in enumerate(((610,420),(770,170),(800,330),(900,90),(880,540),(1400,120),(1480,300),(1540,90),(1440,480),(1550,520),(150,430),(260,540),(380,390),(470,560),(70,580),(560,610),(330,640),(1010,40),(760,600))):o+=path(f'M{x} {y} C{x-16} {y+34} {x-22} {y+50} {x-10} {y+62} C{x+4} {y+72} {x+20} {y+58} {x+14} {y+38}Z',rv)
        X=1150
        def leaf(x,y,a,z,c):return f'<g transform="translate({x} {y}) rotate({a}) scale({z})">'+path('M0 0 C-54 -30 -62 -104 0 -172 C62 -104 54 -30 0 0Z',c)+path(P((-3,-10),(0,-140),(3,-10)),p)+'</g>'
        o+=rbn([(X+70,330),(X+120,180),(X+150,60)],20,20,rd)
        for a,z,c,dx,dy in((-52,1.0,gd,-66,292),(-30,1.15,gn,-56,286),(-4,1.2,gd,-40,290),(22,.95,gn,-30,296)):o+=leaf(X+dx,dy,a,z,c)
        o+=''.join(path(P((x-w,322),(x-w+10,y+14),(x-8,y),(x+w-12,y+8),(x+w,322)),c) for x,y,w,c in((X-140,284,46,p),(X+120,270,56,p),(X-64,262,54,sv),(X+36,252,60,p),(X+160,290,34,sv),(X-10,282,46,p)))
        o+=path(P((X-190,330),(X+190,330),(X+136,724),(X-136,724)),sv)+path(P((X+70,330),(X+190,330),(X+136,724),(X+50,724)),sh)+path(rect(X-204,312,X+204,346),k)+path(rect(X-150,706,X+150,736),k)
        for a in(0,1):o+=path(P(*[(X-46+46*math.cos(q)*(1-.3*a),520+56*math.sin(q)*(1-.3*a)) for q in np.linspace(2.2,7.2,30)],*[(X-46+30*math.cos(q),520+38*math.sin(q)) for q in np.linspace(7.2,2.2,30)]),k) if a==0 else ''
        return o+path('M560 740 C800 716 1400 716 1600 736 V800 H560Z',k)+''.join(dash(x,y,w,p) for x,y,w in((130,720,190),(360,750,170),(240,776,150),(480,712,120)))
elif state=='derby23':
    BG,INK,PALE=(54,158,104),(44,20,54),(255,246,226);PINK,DPINK,GOLD,ROOF=(246,120,166),(206,62,118),(255,204,76),(104,112,128);b,k,p,pk,dp,g,rf=map(h,(BG,INK,PALE,PINK,DPINK,GOLD,ROOF))
    TITLE=('肯塔基',(54,54,690,300),PALE,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2023','RUN50 1'
    PANELS=[(PINK,INK),(INK,PALE),(GOLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        o=''
        def spire(x,w,top,base): # octagonal lantern with a tall slate cone
            q=path(rect(x-w*.62,base-96,x+w*.62,base+10),p)+''.join(path(rect(x+u*w-w*.1,base-72,x+u*w+w*.1,base-6),k) for u in(-.38,0,.38))+path(rect(x-w*.74,base-112,x+w*.74,base-92),p)
            return q+path(P((x-w*.66,base-110),(x-w*.3,base-190),(x,top),(x+w*.3,base-190),(x+w*.66,base-110)),rf)+path(P((x,top),(x+w*.3,base-190),(x+w*.66,base-110),(x+w*.12,base-110)),k)+ln((x,top+6),(x,top-56),7,k)
        # the grandstand of Churchill Downs
        o+=path(P((-20,470),(60,424),(1620,424),(1620,470)),rf)+path(rect(-20,466,1620,690),p)+''.join(path(rect(30+i*112,500,104+i*112,560),k)+path(rect(30+i*112,588,104+i*112,632),k) for i in range(15))+path(rect(-20,570,1620,580),dp)
        o+=spire(852,104,150,430)+spire(1310,150,116,430)
        # turf course with its white rail
        o+=path(rect(-20,652,1620,800),h((36,118,76)))+path(rect(-20,712,1620,724),p)+''.join(path(rect(40+i*150,712,52+i*150,800),p) for i in range(11))
        # a Derby hat the size of a house, hung on the right-hand spire
        T_=lambda q:f'<g transform="rotate(-11 1310 330)">{q}</g>'
        hat=el(1310,352,296,70,k)+el(1310,338,290,62,pk)+el(1310,330,196,36,dp)+path('M1158 326 C1150 196 1216 148 1310 148 C1404 148 1470 196 1462 326 C1420 352 1200 352 1158 326Z',pk)+path('M1156 282 C1220 312 1400 312 1464 282 L1462 328 C1420 354 1200 354 1158 328Z',k)
        for x,y,a,c,t_ in((1150,200,26,104,-34),(1106,232,24,96,-58),(1196,172,22,96,-12)):hat+=f'<g transform="rotate({t_} {x} {y})">{el(x,y,a,c,p)}{ln((x,y-84),(x,y+90),5,g)}</g>'
        def rose(x,y,z,c0,c1):return el(x,y,z,z*.94,c1)+el(x-z*.14,y-z*.1,z*.74,z*.68,c0)+rb([(x-z*.42,y),(x-z*.05,y-z*.44),(x+z*.36,y-z*.08),(x,y+z*.3),(x-z*.16,y-z*.02)],z*.1,z*.1,c1)
        for x,y in((1122,306),(1288,262),(1230,350)):hat+=path(P((x-34,y),(x,y-22),(x+34,y),(x,y+22)),h((36,118,76)))
        hat+=rose(1166,278,50,h((240,60,70)),h((150,22,54)))+rose(1244,312,42,g,h((214,128,30)))+rose(1118,326,34,p,dp)
        o+=T_(hat)
        # four runners on the infield path
        def run(x,y,c,z):
            L=lambda q,w,f:path(ribbon(np.array([(x+u*z,y+v*z) for u,v in q],float),np.full(len(q),w*z)),f)
            return L([(0,0),(16,26),(-4,48)],11,k)+L([(0,0),(-14,26),(-40,30)],11,k)+L([(4,-44),(-16,-26),(-6,-10)],9,k)+L([(4,-46),(24,-26),(38,-40)],9,k)+L([(6,-44),(0,0)],24,c)+el(x+10*z,y-66*z,13*z,14*z,k)
        for x,c in((120,g),(390,pk),(660,h((92,184,232))),(930,p),(1200,g),(1470,pk)):o+=run(x,736,c,.95)
        return o
elif state=='derby24':
    BG,INK,PALE=(38,172,186),(18,32,66),(255,247,228);RED,DRED,GOLD,GRASS,LGR=(226,44,58),(150,18,46),(252,188,62),(30,112,92),(94,178,104);b,k,p,rd,dr,g,gr,lg=map(h,(BG,INK,PALE,RED,DRED,GOLD,GRASS,LGR))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2024','RUN50 1'
    PANELS=[(RED,PALE),(INK,PALE),(GOLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        o=''
        # low skyline of Louisville
        for x,w,t in((60,70,560),(140,54,520),(204,76,586),(290,62,490),(362,70,548),(442,50,516),(502,84,572),(596,58,500),(664,70,560)):o+=path(rect(x,t,x+w,700),k)+''.join(path(rect(x+12+u*20,t+18+v*34,x+20+u*20,t+32+v*34),g) for u in range(int((w-14)//20)) for v in range(2) if (u+v+x)%3)
        # bluegrass hills and the road
        o+=path('M-20 660 C260 600 560 640 840 668 C1120 696 1380 620 1620 650 V820 H-20Z',lg)+path('M-20 716 C360 680 700 742 1040 716 C1300 698 1460 700 1620 716 V820 H-20Z',gr)
        # two small balloons far off
        def small(x,y,z,c0,c1):return path(f'M{x-58*z} {y} C{x-58*z} {y-84*z} {x+58*z} {y-84*z} {x+58*z} {y} C{x+52*z} {y+40*z} {x+18*z} {y+66*z} {x+14*z} {y+80*z} H{x-14*z} C{x-18*z} {y+66*z} {x-52*z} {y+40*z} {x-58*z} {y}Z',c0)+path(f'M{x-20*z} {y-62*z} C{x-30*z} {y-10*z} {x-16*z} {y+40*z} {x-7*z} {y+80*z} H{x+7*z} C{x+16*z} {y+40*z} {x+30*z} {y-10*z} {x+20*z} {y-62*z} Z',c1)+ln((x-12*z,y+80*z),(x-9*z,y+100*z),3,k)+ln((x+12*z,y+80*z),(x+9*z,y+100*z),3,k)+path(rect(x-12*z,y+100*z,x+12*z,y+118*z),k)
        o+=small(842,190,.95,g,p)+small(960,420,.62,p,rd)
        # the big one is the rose of the medal
        X,Y_=1268,266
        o+=path('M1024 262 C1018 96 1136 22 1268 22 C1400 22 1518 96 1512 262 C1506 384 1374 470 1334 548 H1202 C1162 470 1030 384 1024 262Z',k)+path('M1040 262 C1034 110 1146 38 1268 38 C1390 38 1502 110 1496 262 C1490 376 1362 458 1324 534 H1212 C1174 458 1046 376 1040 262Z',rd)
        for q in('M1040 262 C1034 150 1104 78 1184 52 C1096 130 1090 360 1236 534 H1212 C1174 458 1046 376 1040 262Z','M1496 262 C1502 150 1432 78 1352 52 C1440 130 1446 360 1300 534 H1324 C1362 458 1490 376 1496 262Z'):o+=path(q,dr)
        # the medal's rose on a cream disc
        o+=el(1268,246,138,138,g)+el(1268,246,128,128,p)
        for x,y in((1190,268),(1346,268)):o+=el(x,y,52,44,k)+el(x,y,44,36,rd)
        for x,y in((1216,206),(1320,206)):o+=el(x,y,52,44,k)+el(x,y,44,36,rd)
        o+=el(1268,178,58,38,k)+el(1268,178,50,30,rd)+el(1268,262,80,84,k)+el(1268,262,71,75,rd)+rb([(1204,232),(1268,262),(1332,232)],8,8,k)+rb([(1268,300),(1244,282),(1254,254),(1290,258),(1296,292),(1266,318),(1228,300)],10,8,g)+path('M1176 318 C1206 300 1232 312 1244 336 C1216 346 1188 340 1176 318Z',gr)+path('M1360 318 C1330 300 1304 312 1292 336 C1320 346 1348 340 1360 318Z',gr)
        for a,c in((1206,1222),(1330,1314),(1248,1252),(1288,1284)):o+=ln((a,546),(c,604),5,k)
        o+=path(rect(1206,600,1330,668),h((176,112,58)))+path(rect(1198,594,1338,610),k)+''.join(ln((1206+i*31,612),(1206+i*31,668),5,h((120,70,40))) for i in range(5))+path(rect(1196,538,1340,554),g)
        # two people waving from the basket
        for x,c in((1242,h((60,92,200))),(1296,h((250,140,176)))):o+=path(rect(x-15,566,x+15,600),c)+el(x,554,13,14,k)
        # the car that chased it: Siqi and me inside
        o+=path(rect(-20,742,1620,790),k)+''.join(path(rect(30+i*150,762,100+i*150,769),g) for i in range(11))
        c_=560
        o+=path(f'M{c_} 752 V704 C{c_} 692 {c_+40} 690 {c_+56} 686 L{c_+92} 640 H{c_+212} L{c_+254} 686 C{c_+300} 690 {c_+316} 700 {c_+316} 718 V752Z',p)+path(P((c_+74,686),(c_+104,652),(c_+148,652),(c_+148,686)),b)+path(P((c_+160,686),(c_+160,652),(c_+204,652),(c_+234,686)),b)+el(c_+122,674,10,12,k)+el(c_+188,674,10,12,k)+ln((c_,722),(c_+316,722),7,rd)+el(c_+310,710,9,8,g)
        for x in(c_+64,c_+252):o+=el(x,754,30,29,k)+el(x,754,13,13,p)
        for y,l in((690,90),(716,130),(740,80)):o+=ln((c_-34,y),(c_-34-l,y),6,p)
        return o
elif state=='derby25':
    BG,INK,PALE=(250,132,58),(28,34,92),(255,246,226);BLUE,PINK,GOLD,TEAL,SKYL=(44,112,214),(255,164,186),(255,216,92),(30,140,150),(255,178,104);b,k,p,bl,pk,g,te,sk=map(h,(BG,INK,PALE,BLUE,PINK,GOLD,TEAL,SKYL))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2025','RUN50 1'
    PANELS=[(BLUE,PALE),(INK,PALE),(PINK,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        o=''
        # Friday evening over the river: setting sun and the Big Four Bridge
        o+=el(470,600,120,120,g)+path('M-20 640 C200 628 420 648 660 638 C900 628 1200 646 1620 636 V820 H-20Z',bl)
        for y,x0,x1 in((676,70,250),(700,360,560),(724,150,330),(690,640,800)):o+=ln((x0,y),(x1,y),6,sk)
        o+=path(rect(-20,584,964,600),k)
        for x in(40,300,560,820):o+=path(rect(x-16,590,x+16,664),k)
        for x in(40,300,560):
            o+=rb([(x,584),(x+60,520),(x+130,500),(x+200,520),(x+260,584)],11,11,k)
            for u,t in((60,520),(130,500),(200,520)):o+=ln((x+u,t),(x+u,586),7,k)
            for a,c in(((x+60,522),(x+130,586)),((x+200,522),(x+130,586))):o+=ln(a,c,6,k)
        # small runners crossing the bridge
        for x,c in((120,p),(212,g),(428,pk),(690,p),(770,bl)):o+=el(x+5,546,7,8,k)+path(rect(x-5,552,x+9,572),c)+ln((x+1,570),(x-8,585),5,k)+ln((x+3,570),(x+13,584),5,k)
        # the table and the cake
        o+=path('M880 782 V744 C880 730 890 726 904 726 H1620 V820 H880Z',te)+path(rect(880,742,1620,752),p)
        X=1232
        def tier(x0,x1,t,bt,f,drip,n,d):
            q=path(rect(x0-9,t-9,x1+9,bt+9),k)+path(rect(x0,t,x1,bt),f)+path(rect(x0,t,x1,t+34),drip);w=(x1-x0)/n
            for i in range(n):
                v=(26,48,34,56,30)[i%5]*d;c=x0+w*(i+.5);q+=path(rect(c-w*.34,t+26,c+w*.34,t+30+v),drip)+el(c,t+30+v,w*.34,w*.34,drip)
            return q
        o+=path(rect(930,716,1534,736),k)+tier(966,1498,548,714,p,pk,11,.9)+tier(1046,1418,388,548,bl,p,8,1)
        for i,(x,y) in enumerate(((996,690),(1052,664),(1118,694),(1180,668),(1246,692),(1312,662),(1372,694),(1430,668),(1474,692))):o+=ln((x-7,y-5),(x+7,y+5),9,(bl,g,te,b)[i%4])
        for i,(x,y) in enumerate(((1076,520),(1130,498),(1192,524),(1262,500),(1330,524),(1386,502))):o+=ln((x-7,y+5),(x+7,y-5),9,(g,pk,p)[i%3])
        # fifty, in candles
        five=[(1206,196),(1122,196),(1114,258),(1160,246),(1206,272),(1204,326),(1158,352),(1108,334)]
        o+=path(rect(1146,340,1164,392),k)+path(rect(1302,340,1320,392),k)
        o+=ln((1210,196),(1116,196),44,k)+ln((1122,190),(1114,264),44,k)+rb([(1112,262),(1160,242),(1206,270),(1206,322),(1160,350),(1106,334)],44,44,k)+el(1311,272,68,96,k)
        o+=ln((1206,196),(1122,196),26,g)+ln((1122,196),(1114,260),26,g)+rb([(1114,262),(1160,243),(1206,270),(1206,322),(1160,349),(1110,335)],26,26,g)+el(1311,272,58,86,g)+el(1311,272,32,58,k)+el(1311,272,23,49,b)
        for x in(1164,1311):
            o+=ln((x,178),(x,150),6,k)+path(f'M{x} 64 C{x+40} 106 {x+34} 152 {x} 156 C{x-34} 152 {x-40} 106 {x} 64Z',k)+path(f'M{x} 84 C{x+27} 112 {x+23} 144 {x} 147 C{x-23} 144 {x-27} 112 {x} 84Z',pk)+path(f'M{x} 112 C{x+13} 126 {x+11} 141 {x} 143 C{x-11} 141 {x-13} 126 {x} 112Z',p)
        return o
elif state=='louisville24':
    BG,INK,PALE=(206,174,112),(26,24,32),(255,246,226);RED,GOLD,RUST,OLIVE,BLUE=(212,44,52),(250,196,70),(158,84,40),(112,112,54),(50,84,196);b,k,p,rd,g,ru,ol,bl=map(h,(BG,INK,PALE,RED,GOLD,RUST,OLIVE,BLUE))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2024','RUN50 1'
    PANELS=[(RED,PALE),(INK,GOLD),(PALE,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        rng=np.random.default_rng(2024);o=''
        # first light behind the tall railway bridge
        o+=el(640,560,104,104,g)+path('M-20 590 C240 548 520 610 820 572 C1100 540 1380 596 1620 560 V820 H-20Z',ol)
        o+=path(rect(-20,420,1046,446),k)+path(rect(-20,408,1040,414),k)
        for x in(70,330,590,850):
            o+=ln((x-20,440),(x-46,690),13,k)+ln((x+20,440),(x+46,690),13,k)
            for y,w in((500,26),(566,32),(632,39)):o+=ln((x-w,y),(x+w,y),8,k)
            for y0,w0,y1,w1 in((446,20,500,26),(500,26,566,32),(566,32,632,39)):o+=ln((x-w0,y0),(x+w1,y1),6,k)+ln((x+w0,y0),(x-w1,y1),6,k)
        # the path, with leaves on it
        o+=path('M-20 700 C300 672 760 724 1100 694 C1320 676 1480 700 1620 690 V820 H-20Z',ru)
        for _ in range(26):x,y=rng.uniform(10,1000),rng.uniform(718,774);o+=path(f'M{x-11} {y} Q{x} {y-9} {x+11} {y} Q{x} {y+9} {x-11} {y}Z',(g,rd,p)[int(rng.integers(3))])
        # the last mile sign, wearing a doctoral cap
        X=1210;s=path(rect(X-15,560,X+15,760),k)
        s+=path(rect(X-178,262,X+178,604),k)+path(rect(X-163,277,X+163,589),rd)+path(rect(X-163,277,X+163,322),ol)+''.join(ln((X-140+i*56,300),(X-112+i*56,300),9,p) for i in range(6))
        two=[(X-128,396),(X-112,352),(X-70,346),(X-34,376),(X-44,430),(X-124,548)];six=[(X+128,358),(X+74,372),(X+36,436),(X+34,500),(X+66,552),(X+114,536),(X+126,486),(X+92,450),(X+44,472)]
        s+=rb(two,40,40,p)+ln((X-134,548),(X-22,548),40,p)+rb(six,40,40,p)
        s+=path(rect(X-118,196,X+118,272),k)+path(rect(X-104,214,X+104,262),h((58,60,82)))+path(f'M{X-232} 158 C{X-214} 84 {X-90} 40 {X+4} 40 C{X+104} 40 {X+214} 88 {X+232} 156 C{X+198} 226 {X-190} 228 {X-232} 158Z',k)
        for u in(-150,-62,40,140):s+=rb([(X+4,62),(X+u*.72,104),(X+u*1.1,186)],5,5,h((78,82,110)))
        s+=el(X+4,58,17,12,g)+rb([(X+4,58),(X+110,66),(X+222,132),(X+246,232)],11,11,g)+path(f'M{X+232} 226 H{X+262} L{X+276} 338 H{X+220}Z',g)+''.join(ln((X+236+i*8,258),(X+232+i*11,334),3.5,ru) for i in range(4))+path(rect(X+229,222,X+265,242),k)
        o+=f'<g transform="rotate(-7 {X} 700)">{s}</g>'
        # reeds and the red berries of the water stop
        for x in range(940,1620,15):
            y=rng.uniform(574,668);z=rng.uniform(-26,26);o+=rb([(x,800),(x+z*.3,(y+800)/2),(x+z,y)],6,4,(ru,ol,k)[int(rng.integers(3))]) if abs(x-X)>120 or y>640 else ''
        for cx,cy,n in((1020,730,24),(1420,720,30),(1560,736,20),(1210,756,16)):
            for _ in range(n):x,y=cx+rng.normal(0,46),cy+rng.normal(0,22);z=rng.uniform(8,14);o+=el(x,y,z+4,z+4,k)+el(x,y,z,z,rd)+el(x-z*.3,y-z*.3,z*.25,z*.25,p)
        return o
elif state=='cincinnati':
    BG,INK,PALE=(70,84,158),(20,22,48),(255,244,228);GOLD,PINK,SKY,RIV=(252,190,52),(250,140,168),(150,196,232),(34,58,118);b,k,p,g,pk,sk,rv=map(h,(BG,INK,PALE,GOLD,PINK,SKY,RIV))
    TITLE=('俄亥俄',(54,54,690,300),PALE,16);CITY,YEAR,NO=('辛辛那提',(446,824,1088,954),40),'2023','RUN50 2'
    PANELS=[(PINK,INK),(INK,GOLD),(SKY,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        rng=np.random.default_rng(25);o=''
        # rain, slanting
        for _ in range(64):
            x,y=rng.uniform(0,1620),rng.uniform(20,640)
            if x<730 and y<330:continue
            n=rng.uniform(26,54);o+=ln((x,y),(x-n*.34,y+n),5,sk)
        # the blue suspension bridge over the Ohio river
        cab=lambda x:420+206*(1-((x-800)/440)**2) if 360<=x<=1240 else (420+ (360-x)*.58 if x<360 else 420+(x-1240)*.58)
        for x in range(-10,1640,38):
            y=cab(x)
            if y<636:o+=ln((x,y),(x,646),4,sk)
        o+=rb([(x,cab(x)) for x in range(-20,361,60)],12,12,k)+rb([(x,cab(x)) for x in range(360,1241,80)],12,12,k)+rb([(x,cab(x)) for x in range(1240,1621,60)],12,12,k)
        o+=path(rect(-20,634,1620,664),k)+path(rect(-20,640,1620,648),sk)
        for X in(360,1240):
            o+=path(f'M{X-56} 800 V408 H{X-44} V384 H{X+44} V408 H{X+56} V800Z',k)+path(f'M{X-44} 800 V420 H{X+44} V800Z',h((176,104,92)))+path(f'M{X-22} 634 V500 Q{X} 456 {X+22} 500 V634Z',k)+path(rect(X-44,436,X+44,446),k)
        o+=path(rect(-20,634,1620,660),k)+path(rect(-20,641,1620,649),sk)
        o+=path('M-20 704 C60 684 120 724 200 704 S360 684 440 704 S600 724 680 704 S840 684 920 704 S1080 724 1160 704 S1320 684 1400 704 S1560 724 1640 704 V820 H-20Z',rv)
        for y,d0 in((736,0),(764,46)):
            for x in range(-40+d0,1620,128):o+=rb([(x,y),(x+20,y-9),(x+40,y),(x+60,y+8),(x+78,y)],5,5,sk)
        keep_,o=o,''
        # the golden pig with wings, leaping
        q=''
        q+=rb([(826,330),(790,300),(806,262),(836,276),(822,306),(784,296),(764,262)],15,11,k)+rb([(826,330),(790,300),(806,262),(836,276),(822,306),(784,296),(764,262)],6,3,g)
        wing=lambda X,Y,S,f:path(f'M{X} {Y} C{X-70*S} {Y-60*S} {X-96*S} {Y-170*S} {X-50*S} {Y-236*S} C{X-34*S} {Y-196*S} {X-16*S} {Y-186*S} {X+4*S} {Y-232*S} C{X+20*S} {Y-186*S} {X+40*S} {Y-178*S} {X+66*S} {Y-206*S} C{X+74*S} {Y-150*S} {X+90*S} {Y-136*S} {X+118*S} {Y-146*S} C{X+112*S} {Y-76*S} {X+84*S} {Y-20*S} {X+50*S} {Y+10*S}Z',f)
        for a,c in(((884,420),(812,500)),((956,446),(912,540)),((1150,440),(1226,512)),((1094,452),(1138,548))):q+=ln(a,c,62,k)+ln(a,c,40,g)+el(c[0],c[1],31,27,k)
        q+=el(1010,360,206,142,k)+el(1010,360,188,124,g)
        q+=path('M850 408 C920 470 1080 476 1160 420 C1110 490 920 500 850 408Z',h((222,140,34)))
        q+=path('M1150 252 L1158 160 L1232 214Z',k)+path('M1166 236 L1171 184 L1214 214Z',pk)+path('M1246 212 L1300 146 L1322 236Z',k)+path('M1262 214 L1294 174 L1306 228Z',pk)
        q+=el(1232,318,128,116,k)+el(1232,318,111,99,g)
        q+=el(1326,352,58,54,k)+el(1328,352,43,39,pk)+el(1316,350,8,14,k)+el(1342,350,8,14,k)
        q+=rb([(1220,404),(1254,420),(1290,408)],9,9,k)+el(1160,366,20,14,pk)
        o=keep_+sil(wing(1060,262,1.02,k),p)+sil(o+q,g)
        # water thrown up under the feet
        for x,y,z in((800,610,13),(846,656,18),(900,604,10),(1210,690,15),(1180,640,11),(1300,668,13),(980,640,12),(1060,676,16)):o+=path(f'M{x} {y-z*2} C{x+z*1.5} {y-z*.2} {x+z} {y+z} {x} {y+z} C{x-z} {y+z} {x-z*1.5} {y-z*.2} {x} {y-z*2}Z',k)+path(f'M{x} {y-z*1.2} C{x+z*.9} {y} {x+z*.6} {y+z*.6} {x} {y+z*.6} C{x-z*.6} {y+z*.6} {x-z*.9} {y} {x} {y-z*1.2}Z',sk)
        return o
elif state=='greer':
    BG,INK,PALE=(250,222,116),(28,38,92),(255,249,230);BLU,GRN,COR=(52,86,190),(62,150,92),(232,92,60);b,k,p,bl,gr,co=map(h,(BG,INK,PALE,BLU,GRN,COR));mu,dm,mz=h((112,118,158)),h((78,84,126)),h((240,226,206))
    TITLE=('南卡',(54,54,610,318),INK,34);CITY,YEAR,NO=('格里尔',(498,814,1036,964),90),'2024','RUN50 18'
    PANELS=[(BLU,PALE),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        # the travel trailer they slept in, parked on the grass under two pines (the mule looked like every other animal poster, user 2027-01-02)
        o=path('M0 640 C300 590 700 600 1000 612 C1300 620 1500 600 1600 604 V800 H0Z',gr)
        for x,y,z in((1440,650,1.15),(1290,640,.8),(150,660,.72)):o+=path(rect(x-10*z,y-90*z,x+10*z,y+10*z),k)+''.join(path(P((x-(118-i*22)*z,y-(60+i*92)*z),(x,y-(230+i*92)*z),(x+(118-i*22)*z,y-(60+i*92)*z)),k) for i in range(4))
        o+=path('M420 690 V470 C420 400 470 372 540 372 H1130 C1196 372 1226 420 1226 480 V690Z',p)+path('M420 600 H1226 V690 H420Z',bl)+path('M420 574 H1226 V592 H420Z',co)
        o+=path(rect(500,430,660,530)+' '+rect(980,430,1150,530),k)+path(rect(576,430,584,530)+' '+rect(1061,430,1069,530),p)+path('M760 690 V440 C760 424 770 416 786 416 H870 C886 416 896 424 896 440 V690Z',co)+path(rect(790,450,866,530),k)
        o+=path('M700 392 H1010 L1050 452 H660Z',co)+''.join(path(f'M{700+i*78} 392 h39 l{(i-1.5)*5+2:.0f} 60 h-45Z',p) for i in range(4))
        o+=''.join(f'<circle cx="{x}" cy="700" r="42" fill="{k}"/><circle cx="{x}" cy="700" r="17" fill="{p}"/>' for x in(560,660))+path(P((1226,668),(1350,700),(1350,716),(1226,696)),k)+path(rect(1336,700,1350,746),k)+path(rect(786,690,870,706)+' '+rect(774,716,882,730),k)
        return o+path('M0 742 C500 726 1100 730 1600 744 V800 H0Z',h((40,112,74)))
elif state=='little-rock':
    BG,INK,PALE=(216,112,156),(50,22,48),(255,243,230);GRN,DGR,ORG=(92,158,62),(48,104,52),(250,138,46);b,k,p,r,dg,og=map(h,(BG,INK,PALE,GRN,DGR,ORG))
    TITLE=('阿肯色',(54,54,678,310),PALE,18);CITY,YEAR,NO=('小石城',(498,814,1036,964),90),'2024','RUN50 17'
    PANELS=[(ORG,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def flower(x,y,z,a):
        g=''.join(f'<path d="M0 0 C-26 -24 -22 -62 0 -78 C22 -62 26 -24 0 0Z" fill="{p}" transform="rotate({t})"/>' for t in(-64,-32,0,32,64))
        return f'<g transform="translate({x} {y}) rotate({a}) scale({z})">{g}<circle r="13" fill="{og}"/></g>'
    def art():
        o=f'<path d="M0 742 L0 640 C200 600 420 640 700 660 C1000 680 1300 640 1600 650 V800 H0Z" fill="{h((104,50,92))}"/><g transform="translate(0 742) scale(1 .88) translate(0 -742)">'
        # capitol: wings, columns, drum, dome, lantern
        x=420;o+=path(rect(x-330,606,x+330,742),p)+path(rect(x-342,590,x+342,610),p)+path(rect(x-120,560,x+120,742),p)+path(P((x-140,562),(x,506),(x+140,562)),p)
        o+=path(' '.join(rect(u,628,u+22,706) for u in[*range(x-312,x-140,42),*range(x+138,x+310,42)]),k)+path(' '.join(rect(x-100+i*42,580,x-100+i*42+16,742) for i in range(6) if i<5),k)
        o+=path(rect(x-76,452,x+76,512),p)+path(' '.join(rect(x-62+i*28,464,x-62+i*28+12,506) for i in range(5)),k)+path(f'M{x-88} 454 C{x-88} 372 {x-40} 350 {x} 350 C{x+40} 350 {x+88} 372 {x+88} 454Z',p)+path(rect(x-14,318,x+14,354),p)+path(P((x-12,320),(x,286),(x+12,320)),og)+'</g>'
        # the T. rex of the medal leans in from the edge: only the head, jaws open at the dome
        o+=path('M1600 120 C1500 84 1420 92 1330 130 C1210 140 1060 170 930 236 C880 264 876 320 896 352 L1290 420 L1330 470 L1000 500 C960 516 956 560 990 584 C1120 640 1260 650 1380 640 C1460 690 1540 720 1600 730Z',r)
        o+=''.join(path(P((x,y),(x+44,y+8),(x+16,y+z)),p) for x,y,z in((912,346,64),(966,356,52),(1020,365,62),(1074,374,48),(1128,383,58),(1182,392,46),(1234,402,46)))+''.join(path(P((x,y),(x+40,y-4),(x+22,y-z)),p) for x,y,z in((1010,508,46),(1062,504,54),(1116,499,44),(1170,494,48),(1222,489,38)))
        o+=path('M948 262 C966 248 990 246 1000 256 C984 268 966 274 948 262Z',dg)+path('M1330 196 C1370 176 1420 180 1444 206 C1420 226 1360 228 1330 196Z',dg)+''.join(rbn([(x,y),(x+34,y+50),(x+30,y+112)],20,5,dg) for x,y in((1470,210),(1530,260),(1450,420),(1540,470),(1500,600)))
        return o
elif state=='oak-island':
    BG,INK,PALE=(240,184,190),(18,44,62),(255,244,230);GRN,LIM,YEL=(34,122,78),(176,214,74),(250,196,70);b,k,p,r,lm,y_=map(h,(BG,INK,PALE,GRN,LIM,YEL))
    TITLE=('北卡',(54,54,610,318),INK,34);CITY,YEAR,NO=('橡树岛',(498,814,1036,964),90),'2024','RUN50 16'
    PANELS=[(GRN,PALE),(INK,PALE),(YEL,INK)];BAND,LINE=INK,PALE
    def art():
        # the Oak Island light, grey, white and black, and the beach houses on stilts (no more octopus: too many animal posters, user 2027-01-02)
        X=np.arange(-20,1641,10);sand=h((252,226,178));o=path(P(*zip(X,612+5*np.sin(X/60)),(1640,800),(-20,800)),h((38,132,150)))+''.join(dash(x,y,w,p) for x,y,w in((240,640,160),(520,660,200),(700,634,130),(1500,646,150)))
        o+=path('M0 720 C300 676 700 690 1000 668 C1250 650 1450 660 1600 672 V800 H0Z',sand)
        for x,w,hh,c in((70,170,120,r),(290,150,150,y_),(490,180,112,h((226,98,92))),(1370,190,136,h((70,120,186)))):
            y=626;o+=''.join(path(rect(x+d,y-4,x+d+9,y+84),k) for d in(8,w//2-4,w-18))+path(rect(x,y-hh,x+w,y),c)+path(P((x-20,y-hh+4),(x+w/2,y-hh-70),(x+w+20,y-hh+4)),k)+path(rect(x+24,y-hh+28,x+60,y-hh+74)+' '+rect(x+w-60,y-hh+28,x+w-24,y-hh+74),p)+path(rect(x-14,y-10,x+w+14,y+4),p)
        x=1090;o+=path(P((x-84,720),(x-80,540),(x+80,540),(x+84,720)),h((150,156,160)))+path(P((x-80,540),(x-76,330),(x+76,330),(x+80,540)),p)+path(P((x-76,330),(x-72,166),(x+72,166),(x+76,330)),k)
        o+=path(rect(x-94,150,x+94,172),k)+path(rect(x-54,92,x+54,152),y_)+path(' '.join(rect(x+d,92,x+d+9,152) for d in(-54,-5,45)),k)+path(P((x-70,94),(x,46),(x+70,94)),k)
        o+=path(P((x+60,106),(1600,40),(1600,190),(x+60,138)),p,'opacity=".55"')+path(P((x-60,106),(740,60),(740,176),(x-60,138)),p,'opacity=".55"')
        return o+path(rect(x-16,660,x+16,722),k)+''.join(rbn([(u,790),(u+a*.4,740),(u+a,700)],7,2,r) for u in range(20,1600,110) for a in(-26,4,30))
elif state=='miami':
    BG,INK,PALE=(140,214,190),(24,40,84),(255,246,228);PNK,SUN=(242,92,138),(252,186,48);b,k,p,r,y_=map(h,(BG,INK,PALE,PNK,SUN))
    TITLE=('佛罗里达',(48,52,868,308),INK,34);CITY,YEAR,NO=('迈阿密',(498,814,1036,964),90),'2024','RUN50 15'
    PANELS=[(PNK,PALE),(INK,PALE),(SUN,INK)];BAND,LINE=INK,PALE
    def art():
        cx,cy=1210,380;o='';X=np.arange(-20,1641,10)
        for n in range(20): # the medal: wavy sun rays
            m=n*np.pi/10;L=340 if n%2 else 300;c,s=np.cos(m),np.sin(m);at=lambda u,v:(cx+u*c-v*s,cy+u*s+v*c)
            q=[at(*z) for z in((215,-36),(262,-10),(L,8),(262,24),(215,34))];o+=f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f} Q{q[1][0]:.1f} {q[1][1]:.1f} {q[2][0]:.1f} {q[2][1]:.1f} Q{q[3][0]:.1f} {q[3][1]:.1f} {q[4][0]:.1f} {q[4][1]:.1f}Z" fill="{y_}"/>'
        o+=f'<circle cx="{cx}" cy="{cy}" r="226" fill="{y_}"/>'
        # Art Deco hotel: stepped front, fin, eyebrows over the windows
        o+=path(' '.join([rect(110,520,690,760),rect(210,470,590,530),rect(330,420,470,480)]),p)+path(rect(384,352,416,700),r)+path(' '.join([rect(110,520,330,530),rect(470,520,690,530),rect(210,470,330,480),rect(470,470,590,480)]),r)
        for yy in(566,636):
            o+=path(' '.join(rect(x,yy,x+56,yy+34) for x in(140,216,292,452,528,604)),k)+path(' '.join(rect(x,yy-12,x1,yy-5) for x,x1 in((130,360),(440,670))),r)
        o+=path(' '.join(rect(x,696,x+56,760) for x in(140,216,292,452,528,604)),k)+path(rect(100,680,700,690),r)
        for x,tp,ln in((742,470,-14),(54,560,10)): # two slim palms beside it
            o+=path(ribbon([(x,760),(x+ln*.4,(760+tp)/2),(x+ln,tp)],[13,10,8]),k)
            for a0,l in((-160,86),(-125,76),(-90,62),(-55,76),(-20,86),(15,72),(165,72)):
                m=np.radians(a0);e=(x+ln+l*np.cos(m),tp+l*np.sin(m)+26);q=(x+ln+l*.6*np.cos(m),tp+l*.75*np.sin(m)-14);o+=f'<path d="M{x+ln} {tp} Q{q[0]:.0f} {q[1]:.0f} {e[0]:.0f} {e[1]:.0f} Q{q[0]:.0f} {q[1]+20:.0f} {x+ln} {tp+8}Z" fill="{k}"/>'
        o+=path(P(*zip(X,748+5*np.sin(X/60)),(1640,820),(-20,820)),k)
        # flamingo
        neck=spline([(1268,430),(1180,400),(1108,350),(1112,270),(1172,226),(1180,160),(1120,126),(1066,150)]);f=path(ribbon(neck,np.interp(np.linspace(0,1,len(neck)),[0,.25,1],[86,46,36])),r)
        f+=f'<ellipse cx="1066" cy="152" rx="40" ry="30" fill="{r}" transform="rotate(-20 1066 152)"/>'
        f+=f'<path d="M1046 126 Q1002 138 986 186 Q982 214 996 222 Q1012 190 1056 178Z" fill="{p}"/><path d="M991 172 Q980 200 988 226 Q1004 222 1014 194Z" fill="{k}"/><circle cx="1070" cy="146" r="6.5" fill="{k}"/>'
        f+=f'<path d="M1150 420 C1180 340 1330 330 1400 400 C1430 430 1462 448 1496 452 C1470 482 1440 486 1420 486 C1380 540 1230 548 1176 498 C1150 474 1142 448 1150 420Z" fill="{r}"/>'
        f+=''.join(f'<path d="M{x0} {y0} Q{x0+80} {y0+62} {x0+196} {y0+30}" stroke="{p}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x0,y0 in((1216,404),(1222,436),(1240,466)))
        f+=path(ribbon([(1284,520),(1290,620),(1284,756)],[16,13,13]),r)+path(ribbon([(1330,516),(1392,600),(1296,640)],[16,13,11]),r)+path(P((1250,760),(1284,742),(1326,760)),r)+f'<circle cx="1290" cy="630" r="11" fill="{r}"/>'
        o+=f+path(' '.join([wave(776,40,560,0,6),wave(770,930,1180,1,6),wave(776,1340,1570,2,6)]),y_)
        return o
elif state=='orlando':
    BG,INK,PALE=(164,140,216),(46,26,88),(255,244,226);ORG=(250,140,36);b,k,p,r=map(h,(BG,INK,PALE,ORG))
    TITLE=('佛罗里达',(48,52,868,308),PALE,34);CITY,YEAR,NO=('奥兰多',(498,814,1036,964),90),'2024','RUN50 15'
    PANELS=[(ORG,INK),(INK,PALE),(ORG,INK)];BAND,LINE=INK,PALE
    def art():
        cx,cy=1180,410;o=f'<circle cx="{cx}" cy="{cy}" r="330" fill="{r}"/><circle cx="{cx}" cy="{cy}" r="302" fill="{p}"/>'
        for n in range(10): # orange segments with rounded corners
            m=np.radians(n*36+18);q=[(cx+30*np.cos(m)+u*np.cos(m+v),cy+30*np.sin(m)+u*np.sin(m+v)) for u,v in((8,0),(238,-.262),(246,-.13),(248,0),(246,.13),(238,.262))]
            o+=f'<path d="{P(*q)}" fill="{r}" stroke="{r}" stroke-width="18" stroke-linejoin="round"/>'
        f='';X=np.arange(-20,1641,10)
        def tower(x,w,top,bot,cone,c=k,flag=True): # shaft, flared head, cone roof
            g=path(rect(x-w,top,x+w,bot),c)+path(P((x-w,top+40),(x-w-12,top+16),(x-w-12,top),(x+w+12,top),(x+w+12,top+16),(x+w,top+40)),c)+path(P((x-w-18,top+2),(x,top-cone),(x+w+18,top+2)),c)
            if flag:g+=path(rect(x-2.5,top-cone-34,x+2.5,top-cone+10),c)+path(P((x+2,top-cone-34),(x+34,top-cone-24),(x+2,top-cone-14)),c)
            return g
        f+=tower(1180,40,310,700,170)+tower(1106,27,420,700,120)+tower(1254,27,420,700,120)+tower(1028,30,512,720,118)+tower(1332,30,512,720,118)+tower(962,22,590,720,88,flag=False)+tower(1398,22,590,720,88,flag=False)
        f+=path(rect(962,604,1398,760),k)+path(' '.join(rect(x,586,x+22,610) for x in range(968,1390,38)),k)
        f+=path(P((1100,604),(1180,500),(1260,604)),k)
        f+=path(arch(1180,46,682,770),p)+path(arch(1180,32,686,770),r)
        f+=path(' '.join([arch(1180,10,352,394),arch(1180,10,432,474),arch(1106,7,462,496),arch(1254,7,462,496),arch(1028,7,552,586),arch(1332,7,552,586),arch(1080,8,648,690),arch(1280,8,648,690),arch(1012,7,650,688),arch(1348,7,650,688)]),p)
        o+=f+path(P(*zip(X,742+12*np.sin(X/210+1)),(1640,820),(-20,820)),k)
        # the running road up to the gate
        o+=path(P((1150,752),(1210,752),(1080,800),(820,800)),p)
        for x,y,z in((250,500,104),(560,430,74),(742,590,50)): # fireworks over the left side
            c=(p,r,p)[(x//10)%3]
            for n in range(14):
                m=n*np.pi/7+.1;d=(np.cos(m),np.sin(m));o+=f'<line x1="{x+d[0]*z*.36:.1f}" y1="{y+d[1]*z*.36:.1f}" x2="{x+d[0]*z*.82:.1f}" y2="{y+d[1]*z*.82:.1f}" stroke="{p if n%2 else r}" stroke-width="{z*.085:.1f}" stroke-linecap="round"/><circle cx="{x+d[0]*z:.1f}" cy="{y+d[1]*z:.1f}" r="{z*.05:.1f}" fill="{p if n%2 else r}"/>'
            o+=f'<path d="M{x} {y+z*1.3:.0f} Q{x+6} {(y+z*1.3+745)/2:.0f} {x+22} 745" stroke="{p}" stroke-width="5" fill="none" stroke-dasharray="3 15" stroke-linecap="round"/>'
        return o
elif state=='huntsville':
    BG,INK,PALE=(112,112,56),(30,26,34),(250,240,216);RED=(218,58,42);b,k,p,r=map(h,(BG,INK,PALE,RED))
    TITLE=('阿拉巴马',(48,52,868,308),PALE,34);CITY,YEAR,NO=('亨茨维尔',(456,814,1078,964),60),'2025','RUN50 28'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=path(rect(1060,0,1400,800),r)+path(rect(1030,0,1044,800),r)+path(rect(1416,0,1430,800),r)  # one red band straight up
        X=np.arange(-20,1641,10);o+=path(P(*zip(X,664+16*np.sin(X/260+.6)),(1640,820),(-20,820)),k)
        # the rocket garden far behind
        for x,z in((560,.62),(668,.46),(770,.54)):o+=path(P((x-15*z,690),(x-15*z,500+(1-z)*120),(x,420+(1-z)*190),(x+15*z,500+(1-z)*120),(x+15*z,690)),p)+path(P((x-34*z,692),(x-15*z,610),(x+15*z,610),(x+34*z,692)),p)+path(rect(x-15*z,590,x+15*z,602),k)
        f=''
        def bit(x0,x1,y0,y1,c=p):return path(rect(x0,y0,x1,y1),c)
        f+=path(P((1172,664),(1126,760),(1172,742)),p)+path(P((1288,664),(1334,760),(1288,742)),p) # fins
        f+=path(P((1172,742),(1172,452),(1186,426),(1186,286),(1204,246),(1204,196),(1219,150),(1224,148),(1224,112),(1230,70),(1236,112),(1236,148),(1241,150),(1256,196),(1256,246),(1274,286),(1274,426),(1288,452),(1288,742)),p)
        g=' '.join(rect(*q) for q in((1172,452,1288,464),(1186,286,1274,296),(1204,196,1256,204),(1172,560,1288,570),(1186,408,1230,426),(1172,640,1201,742),(1230,640,1259,742),(1201,570,1230,640),(1259,570,1288,640),(1230,340,1274,408)))
        f+=path(g,k)+path(rect(1196,476,1206,552),r)
        o+=f
        # smoke, round as cotton
        c=((1040,770,62),(1110,742,58),(1182,770,60),(1262,768,62),(1338,740,60),(1412,772,64),(1490,786,50),(964,790,46))
        o+=''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{p}"/>' for x,y,q in c)+path(rect(950,780,1520,830),p)
        o+=''.join(f'<path d="M{x-q*.5:.0f} {y-q*.05:.0f} q{q*.42:.0f} {-q*.62:.0f} {q*.95:.0f} {-q*.12:.0f}" stroke="{k}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x,y,q in c[:6])
        # cotton on the near side
        for x,y,z in((110,640,1),(246,690,.8),(384,646,.94)):
            o+=path(ribbon(spline([(x+18*z,800),(x+6,y+90*z),(x,y+30*z)]),np.full(81,9*z)),p)
            o+=path(P(*ribbon_pts([(x+8,y+110*z),(x+44*z,y+86*z),(x+78*z,y+92*z)],26*z)),b)+path(P(*ribbon_pts([(x+8,y+128*z),(x-32*z,y+100*z),(x-66*z,y+108*z)],26*z)),b)
            o+=''.join(f'<circle cx="{x+u*z:.0f}" cy="{y+v*z:.0f}" r="{q*z:.0f}" fill="{p}"/>' for u,v,q in((-26,4,29),(26,4,29),(0,-22,31),(0,20,24)))
            o+=path(f'M{x-3*z:.0f} {y+44*z:.0f} q{-40*z:.0f} {-6*z:.0f} {-46*z:.0f} {-34*z:.0f} q{26*z:.0f} {2*z:.0f} {46*z:.0f} {20*z:.0f} q{22*z:.0f} {-18*z:.0f} {50*z:.0f} {-20*z:.0f} q{-6*z:.0f} {30*z:.0f} {-50*z:.0f} {34*z:.0f}Z',r)
        return o
elif state=='omaha':
    BG,INK,PALE=(242,164,30),(8,38,78),(252,234,196);MID=(214,126,14);b,k,p,m=map(h,(BG,INK,PALE,MID))
    TITLE=('内布拉斯加',(48,52,948,308),INK,30);CITY,YEAR,NO=('奥马哈',(498,814,1036,964),90),'2026','RUN50 36'
    PANELS=[(INK,PALE),(PALE,INK),(INK,BG)];BAND,LINE=INK,PALE
    def art():
        X=np.arange(-20,1641,10);hill=lambda y,c:path(P(*zip(X,y),(1640,820),(-20,820)),c)
        o=hill(430+26*np.sin(X/230),p)+hill(500+22*np.sin(X/260+1),b)+hill(556+20*np.sin(X/210+2.2),k)+hill(618+16*np.sin(X/240+.6),p)+hill(672+12*np.sin(X/200+1.8),b)+hill(722+8*np.sin(X/180),k)
        leaf=lambda pts,w,c:path(P(*ribbon_pts(pts,w)),c)
        g=leaf([(-70,420),(-170,250),(-215,40),(-190,-170)],150,p)+leaf([(-70,420),(-170,250),(-215,40),(-190,-170)],126,k)
        g+=leaf([(70,420),(190,280),(250,90),(262,-130)],158,p)+leaf([(70,420),(190,280),(250,90),(262,-130)],134,k)
        ys=np.linspace(-352,420,60);ww=150*np.clip(1-((-ys-10)/352).clip(0)**2.4,0,1)**.5
        cob=P(*zip(ww+13,ys),*zip(-ww[::-1]-13,ys[::-1]));g+=path(cob,k)
        for j,y in enumerate(np.arange(-318,430,48)):
            w=np.interp(y+22,ys,ww)
            for i in range(6):
                u0,u1=(np.sin((i/6-.5)*np.pi*.98+e) for e in(.03,np.pi/6-.03));x0,x1=u0*w,u1*w
                if x1-x0<7:continue
                dy=12*(1-((i-2.5)/2.5)**2);g+=f'<rect x="{x0:.1f}" y="{y+dy:.1f}" width="{x1-x0:.1f}" height="41" rx="{min(15,(x1-x0)/2.4):.1f}" fill="{p if i<4 else b}"/>'
                if i<4:g+=f'<path d="M{x0+(x1-x0)*.72:.1f} {y+dy+8:.1f} q6 14 -2 26" stroke="{b}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        for q,w in(([(-30,470),(-130,390),(-176,270),(-236,170)],120),([(40,470),(120,400),(176,300),(300,190)],130),([(0,480),(-30,420),(-20,330),(-64,250)],96)):
            g+=leaf(q,w+22,p)+leaf(q,w,k)+leaf([(x+4,y) for x,y in q],7,b)
        return o+f'<g transform="translate(1262 400) rotate(13)">{g}</g>'
elif state=='maine':
    BG,INK,PALE=(240,236,218),(8,48,42),(240,236,218);b,k,p=map(h,(BG,INK,PALE))
    TITLE=('缅因',(48,52,588,308),INK,34);CITY,YEAR,NO=('桑福德',(498,814,1036,964),90),'2026','RUN50 35'
    PANELS=[(PALE,INK),(INK,PALE),(PALE,INK)];BAND,LINE=INK,PALE
    def art():
        X=np.arange(-20,1641,10);o=path(P(*zip(X,470+34*np.sin(X/420+1.2)+30*(X/1600)),(1640,820),(-20,820)),k)
        r=spline([(60,540),(420,548),(700,566),(520,606),(250,640),(330,690),(800,690),(1160,712),(1290,760),(1040,830)]);o+=path(ribbon(r,np.interp(np.linspace(0,1,len(r)),np.linspace(0,1,6),[4,16,30,52,92,150])),p)
        o+=path(' '.join(wave(y,x0,x1,q,5) for y,x0,x1,q in((668,300,560,0),(700,520,900,1),(728,900,1180,2),(752,1000,1260,0))),k)+path(' '.join(wave(y,x0,x1,q,5) for y,x0,x1,q in((520,900,1060,0),(740,40,330,1),(762,60,240,2),(600,1330,1540,0))),p)
        def bough(pts,L,w): # a stem with long needles swept towards its tip
            s=spline(pts,26);d=np.gradient(s,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;g=[]
            for i in range(3,len(s)-1):
                t=i/len(s);l=L*(1-.5*t)*(.8+.3*rnd.random())
                for side in(-1,1):
                    a=np.arctan2(d[i,1],d[i,0])+side*(.62+.2*rnd.random());e=s[i]+l*np.array([np.cos(a),np.sin(a)]);n=np.array([-np.sin(a),np.cos(a)])*w
                    g.append(P(s[i]-n,s[i]+(e-s[i])*.6-n*.9,e,s[i]+(e-s[i])*.6+n*.9,s[i]+n))
            return path(' '.join(g),k)+path(ribbon(s,np.linspace(11,3,len(s))),k)+path(ribbon(s,np.linspace(4,.8,len(s))),p)
        main=[(1640,20),(1400,120),(1120,200),(800,330),(640,392)]
        for q in([(1480,86),(1340,70),(1230,40)],[(1300,142),(1130,92),(990,86)],[(1100,206),(930,176),(790,196)],[(1560,54),(1500,200),(1420,330),(1330,450)],[(1610,40),(1590,220),(1540,400),(1470,590)],[(1340,132),(1280,240),(1180,350)],[(1140,196),(1080,310),(970,430)],[(930,272),(870,370),(800,440)]):o+=bough(q,92,5.4)
        return o+bough(main,86,5.4)
elif state=='nashville':
    BG,INK,PALE=(52,40,112),(26,19,60),(246,232,204);GOLD,ROSE=(240,176,58),(196,54,104);b,k,p,s=map(h,(BG,INK,PALE,GOLD))
    TITLE=('田纳西',(48,52,672,308),PALE,34);CITY,YEAR,NO=('纳什维尔',(472,814,1062,964),64),'2023','RUN50 12'
    PANELS=[(ROSE,PALE),(INK,GOLD),(GOLD,INK)];BAND,LINE=INK,GOLD;C=(1190,316)
    def art():
        x,y=C
        o=path(f'M{x} {y+292} C{x-52} {y+292} {x-262} {y-40} {x-236} {y-150} C{x-214} {y-232} {x-90} {y-250} {x} {y-250} C{x+90} {y-250} {x+214} {y-232} {x+236} {y-150} C{x+262} {y-40} {x+52} {y+292} {x} {y+292}Z',s)
        for i,v in enumerate((26,66,40,104,58,88,34)):o+=f'<rect x="{x-117+i*36}" y="{y-60-v}" width="18" height="{2*v}" rx="9" fill="{b}"/>'
        o+=path(rect(-20,648,1620,800),k)
        L=lambda x0,y0,x1,y1,w:f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{p}" stroke-width="{w}"/>'
        for a0 in(-420,220,860,1500):
            w=640;ys=lambda q:632-128*(1-((q-a0-w/2)/(w/2))**2)
            q=np.linspace(a0,a0+w,60);o+='<path d="M'+' L'.join(f'{u:.1f} {ys(u):.1f}' for u in q)+f'" fill="none" stroke="{p}" stroke-width="13"/>'
            n=np.linspace(a0,a0+w,11)
            for i in range(1,10):o+=L(n[i],ys(n[i]),n[i],640,7)
            for i in range(1,9):o+=L(n[i],*( (ys(n[i]),n[i+1],640) if i<5 else (640,n[i+1],ys(n[i+1])) ),4)
        o+=path(rect(-20,630,1620,650),p)+path(' '.join(rect(v-15,650,v+15,800) for v in(220,860,1500)),p)
        for i,yy in enumerate((680,702,724,746,768)):
            q=np.linspace(-20,1620,240);z=yy+(7-i)*np.exp(-((q-x)/210)**2)*np.sin((q-x)/17)
            o+='<path d="M'+' L'.join(f'{u:.1f} {v:.1f}' for u,v in zip(q,z))+f'" fill="none" stroke="{s}" stroke-width="{2.5+i*.6}"/>'
        return o
elif state=='chicago':
    BG,INK,PALE=(126,190,222),(14,36,76),(248,244,232);RED=(204,34,48);b,k,p,r_=map(h,(BG,INK,PALE,RED))
    TITLE=('伊利诺伊',(48,52,868,308),INK,34);CITY,YEAR,NO=('芝加哥',(498,814,1036,964),90),'2023','RUN50 11'
    PANELS=[(INK,PALE),(RED,PALE),(PALE,INK)];BAND,LINE=INK,PALE
    def star(x,y,R):return P(*[(x+(R if i%2==0 else R*.42)*np.sin(i*np.pi/6),y-(R if i%2==0 else R*.42)*np.cos(i*np.pi/6)) for i in range(12)])
    def art():
        o=path(' '.join(star(x,412,52) for x in(110,250,390,530)),r_)
        o+=path(' '.join(rect(x0,y,x1,760) for x0,x1,y in((760,826,560),(832,900,486),(906,960,540),(966,1046,410),(1052,1112,470),(1118,1204,318),(1420,1496,356),(1502,1600,452))),k)
        o+=path('M1238 760 L1266 210 L1366 210 L1394 760Z',k)+path(rect(1284,92,1291,212)+' '+rect(1341,92,1348,212),k)
        for i in range(4): # the Hancock's crossed braces
            y0,y1=226+i*108,226+(i+1)*108;e=lambda y:(1266-28*(y-210)/550+9,1366+28*(y-210)/550-9)
            (a0,a1),(c0,c1)=e(y0),e(y1);o+=f'<path d="M{a0} {y0} L{c1} {y1} M{a1} {y0} L{c0} {y1} M{c0} {y1} L{c1} {y1}" stroke="{b}" stroke-width="5" fill="none"/>'
        o+=path(rect(-20,716,1620,800),k)
        o+=path(rect(800,640,1080,760),k)
        B='M640 690 C612 540 716 432 900 424 C1096 416 1226 520 1232 656 C1236 726 1186 748 1130 736 C1064 720 1036 646 936 646 C836 646 812 724 746 742 C690 754 648 734 640 690Z'
        o+=f'<clipPath id="bean"><path d="{B}"/></clipPath>'+path(B,p,f'stroke="{k}" stroke-width="9"')
        g='';xs=np.linspace(668,1196,19);hs=[30,52,40,78,58,96,70,120,84,150,92,110,64,98,50,76,44,56,30]
        for x,v in zip(xs,hs):
            t=(x-932)/300;y=640-62*(1-t*t);g+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({t*26:.1f})">'+path(rect(-12,-v,12,70),k)+'</g>'
        g+=f'<path d="M640 742 C700 590 820 578 936 578 C1052 578 1170 590 1236 742 L1236 800 L640 800Z" fill="{b}"/><path d="M668 640 C690 520 770 462 880 452" stroke="{b}" stroke-width="13" stroke-linecap="round" fill="none"/>'
        o+=f'<g clip-path="url(#bean)">{g}</g>'+f'<path d="{B}" fill="none" stroke="{k}" stroke-width="9"/>'
        return o+path(' '.join([wave(764,60,560,0,6),wave(768,980,1540,1,6)]),b)
elif state=='st-joseph':
    BG,INK,PALE=(232,172,58),(20,58,46),(250,238,206);RED,MID=(176,38,44),(204,140,34);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('密苏里',(48,52,672,308),INK,34);CITY,YEAR,NO=('圣约瑟夫',(472,814,1062,964),64),'2023','RUN50 10'
    PANELS=[(RED,PALE),(INK,PALE),(PALE,INK)];BAND,LINE=INK,PALE
    HORSE=open(__file__.replace('draw_simple_posters.py','data/st-joseph-horse.txt')).read() # outline of the city's statue, from the author's photo
    def art():
        o='<g transform="rotate(4 1176 400)">'+path(rect(870,140,1480,676),p)+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{b}"/>' for x in range(870,1490,61) for y in(140,676))+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{b}"/>' for y in range(194,660,61) for x in(870,1480))+'</g>';q=np.linspace(-20,1640,300)
        for i in range(5): # cancellation lines of a postmark
            y=430+i*46;z=np.linspace(-20,820,160);o+='<path d="M'+' L'.join(f'{u:.1f} {y+11*np.sin(u/38):.1f}' for u in z)+f'" fill="none" stroke="{m}" stroke-width="9" stroke-linecap="round"/>'
        g=728-26*np.sin((q-250)/330);o+=path(P(*zip(q,g),(1660,820),(-20,820)),k)
        o+=f'<g transform="translate(694 158)"><path d="{HORSE}" fill="{k}" fill-rule="evenodd"/><path d="M424 176 C392 196 376 226 372 256 C366 292 350 316 326 338 M414 250 L502 250 L500 322 L408 312Z" fill="none" stroke="{b}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/></g>'
        return o+path(' '.join([wave(764,60,560,0,6),wave(768,980,1540,1,6)]),b)
elif state=='anchorage':
    BG,INK,PALE=(214,228,234),(18,38,64),(250,251,248);RED,MID=(234,104,28),(150,182,200);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('阿拉斯加',(48,52,868,308),INK,34);CITY,YEAR,NO=('安克雷奇',(498,814,1036,964),90),'2023','RUN50 9'
    PANELS=[(RED,PALE),(INK,PALE),(PALE,INK)];BAND,LINE=INK,PALE
    # black bear crossing the race trail, traced from the photo in the article
    BEAR=[(196,486),(226,462),(246,404),(268,342),(300,296),(350,262),(430,250),(510,254),(580,268),(640,286),(660,282),(676,262),(694,280),(700,306),(722,342),(738,376),(738,402),(722,412),(700,406),(672,390),(640,384),(606,390),(586,410),(572,450),(560,494),(566,520),(592,532),(586,546),(540,546),(492,536),(486,522),(506,510),(504,482),(484,444),(452,436),(424,446),(416,474),(428,500),(456,506),(458,520),(436,530),(404,524),(388,500),(380,468),(352,450),(318,446),(284,466),(244,486),(226,504),(260,518),(258,530),(206,530),(192,508)]
    def art():
        o=''
        o+=path(P((560,760),(700,604),(790,536),(850,560),(960,408),(1020,346),(1066,276),(1120,196),(1168,128),(1196,112),(1236,166),(1290,252),(1336,300),(1384,392),(1440,430),(1510,520),(1660,640),(1660,800),(560,800)),p)
        o+=path(' '.join([P((1196,112),(1236,166),(1290,252),(1336,300),(1384,392),(1440,430),(1510,520),(1660,640),(1660,800),(1330,800),(1300,640),(1262,560),(1284,470),(1230,392),(1246,300),(1200,230),(1210,170)),P((1020,346),(1062,420),(1040,500),(1104,590),(1090,680),(950,760),(1000,640),(970,560),(1004,460)),P((790,536),(850,560),(838,620),(880,690),(800,760),(770,660),(800,600))]),m)
        q=np.linspace(-20,1640,300);g=690-22*np.sin((q-300)/360);t=[]
        for x in np.arange(-10,1640,52):
            z=np.interp(x,q,g)+10;v=54+44*abs(np.sin(x*1.7));t.append(P((x-22,z),(x-12,z-v*.4),(x-15,z-v*.4),(x,z-v),(x+15,z-v*.4),(x+12,z-v*.4),(x+22,z)))
        o+=path(' '.join(t),h((78,116,142)))+path(P(*zip(q,g),(1660,820),(-20,820)),k)
        c=(np.array(BEAR,float)-(192,250))*1.24+(600,346);d=spline(list(c)+[tuple(c[0])],8)
        return o+path(P(*d),k,f'stroke="{b}" stroke-width="0"')+path(' '.join([wave(764,60,560,0,6),wave(768,980,1540,1,6)]),b)
elif state=='denver':
    BG,INK,PALE=(240,196,170),(66,24,44),(255,242,224);RED,MID=(196,70,40),(150,104,140);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('科罗拉多',(48,52,868,308),INK,34);CITY,YEAR,NO=('丹佛',(560,814,974,964),110),'2023','RUN50 8'
    PANELS=[(RED,PALE),(INK,PALE),(PALE,INK)];BAND,LINE=INK,PALE
    # Red Rocks: two tilted slabs, rows of seats between them, the Rockies behind
    def art():
        o=''
        o+=path(P((330,620),(470,470),(560,520),(700,380),(790,440),(900,330),(1000,420),(1090,360),(1200,470),(1330,400),(1620,560),(1620,800),(330,800)),m)
        o+=path(' '.join([P((700,380),(790,440),(772,470),(736,446),(700,474),(656,424)),P((900,330),(1000,420),(972,450),(930,418),(896,452),(846,384)),P((1090,360),(1200,470),(1166,478),(1120,440),(1084,462),(1042,394))]),p)
        o+=path(P((-20,800),(-20,520),(60,440),(150,408),(250,384),(330,352),(392,362),(420,410),(452,520),(500,640),(560,800)),r_)
        o+=path(P((1060,800),(1120,640),(1176,520),(1236,420),(1312,322),(1420,232),(1510,176),(1566,168),(1620,190),(1620,800)),r_)
        cut=[((20,560),(170,488),(386,446)),((60,650),(220,572),(436,540)),((120,740),(280,664),(480,640)),((1240,470),(1400,340),(1590,262)),((1190,574),(1380,440),(1610,366)),((1160,680),(1370,552),(1610,480))]
        for q in cut:
            s=spline(q);o+=path(ribbon(s,9*np.sin(np.pi*np.linspace(0,1,len(s)))**.5+.5),k)
        o+=path(P((500,566),(660,592),(810,600),(960,592),(1120,566),(1420,800),(200,800)),k)
        for i in range(7):
            y=588+i*30;w=300+i*46;x=np.linspace(-1,1,60);c=np.stack([810+w*x,y+34*(1-x**2)],1);o+=path(ribbon(c,np.full(60,18-0*i)),p if i%2==0 else b)
        return o+path(P((-20,776),(1620,776),(1620,820),(-20,820)),k)
elif state=='atlanta':
    BG,INK,PALE=(176,200,120),(14,52,42),(248,242,214);RED,MID=(232,96,62),(112,154,84);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('佐治亚',(48,52,672,308),INK,34);CITY,YEAR,NO=('亚特兰大',(498,814,1036,964),90),'2023','RUN50 7'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the city seen from the Jackson Street Bridge, a Georgia peach for the sun
    def art():
        o=f'<circle cx="1210" cy="286" r="206" fill="{r_}"/>'
        o+=path(P(*ribbon_pts([(1222,86),(1190,170),(1176,270),(1196,380),(1220,478)],7)),p)
        o+=path('M1214 96 C1262 10 1366 6 1424 46 C1376 110 1282 128 1214 96Z',k)
        for x,w,y in((560,92,520),(640,70,440),(842,96,452),(960,64,500),(1330,90,478),(1452,110,526)):o+=path(rect(x,y,x+w,700),m)
        t=[rect(470,560,560,700),rect(596,500,668,700),rect(1034,430,1108,700),rect(1290,540,1372,700),rect(1396,470,1462,700),rect(1500,560,1590,700)]
        t+=[P((720,700),(720,372),(744,372),(744,330),(764,330),(776,232),(788,330),(808,330),(808,372),(832,372),(832,700))]
        t+=[P((886,700),(886,430),(926,392),(966,430),(966,700)),P((1158,700),(1158,330),(1180,330),(1202,286),(1224,330),(1246,330),(1246,700))]
        o+=path(' '.join(t),k)
        w=[]
        for x0,x1,y0 in((738,814,396),(900,952,452),(1050,1092,452),(1174,1230,352),(1410,1448,494),(610,654,524)):
            for y in range(y0,640,30):w.append(rect(x0,y,x1,y+7))
        o+=path(' '.join(w),b)
        o+=path(P((-20,650),(500,626),(1100,626),(1620,656),(1620,820),(-20,820)),k)
        o+=path(P((250,790),(700,632),(752,632),(620,790)),p)+path(P((1000,790),(874,632),(926,632),(1370,790)),p)
        for a,c in(((455,790),(728,632)),((1165,790),(898,632))):
            for i in range(5):
                u,v=(i/5)**.7,((i+.55)/5)**.7;q=lambda s:(c[0]+(a[0]-c[0])*s,c[1]+(a[1]-c[1])*s);x0,y0=q(u);x1,y1=q(v)
                o+=path(P((x0-1-4*u,y0),(x0+1+4*u,y0),(x1+1+4*v,y1),(x1-1-4*v,y1)),k)
        return o
elif state=='honolulu':
    BG,INK,PALE=(246,150,118),(22,46,88),(255,244,222);RED,MID=(252,206,92),(28,136,146);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('夏威夷',(48,52,672,308),INK,34);CITY,YEAR,NO=('火奴鲁鲁',(498,814,1036,964),90),'2022','RUN50 6'
    PANELS=[(INK,PALE),(MID,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the rainbow that came instead of a whale, over Diamond Head and the sea
    def art():
        o=''
        def arc(R,w):
            a=np.linspace(np.pi*1.02,-.02,90);c=np.stack([1100+R*np.cos(a),640-R*np.sin(a)],1);return ribbon(c,np.full(90,w))
        for R,w,c in((468,42,p),(424,42,r_),(380,42,m)):o+=path(arc(R,w),c)
        o+=path(P((330,664),(420,622),(520,596),(600,520),(664,470),(720,452),(770,470),(850,440),(920,392),(980,372),(1040,398),(1100,470),(1170,540),(1290,590),(1420,640),(1480,664)),k)
        for q in(((720,476),(700,560),(640,640)),((850,470),(850,560),(810,640)),((980,404),(970,520),(930,640)),((1070,460),(1090,560),(1090,640)),((1190,576),(1220,620),(1240,648))):o+=path(P(*ribbon_pts(q,9)),b)
        o+=path(P((-20,650),(1620,650),(1620,820),(-20,820)),m)
        for y,x0,n in((684,-40,9),(728,40,9),(772,-60,10)):
            for i in range(n):
                x=x0+i*190;o+=path(P(*ribbon_pts(((x,y),(x+40,y-16),(x+85,y),(x+130,y-14),(x+165,y)),9)),p)
        # palm on the right
        o+=path(P(*ribbon_pts(((1530,800),(1500,640),(1470,500),(1482,360)),46)),k)
        for ex,ey,cx,cy in((1300,300,1380,270),(1290,420,1370,330),(1360,500,1400,400),(1600,240,1540,250),(1610,380,1560,310),(1470,210,1460,270),(1580,480,1560,400)):
            o+=path(P(*ribbon_pts(((1482,350),(cx,cy),(ex,ey)),44)),k)
        return o
elif state=='delaware':
    BG,INK,PALE=(116,52,104),(44,20,58),(252,232,204);SUN,MARSH=(248,160,56),(34,104,102);b,k,p,s_,m=map(h,(BG,INK,PALE,SUN,MARSH))
    TITLE=('特拉华',(48,52,672,308),PALE,34);CITY,YEAR,NO=('威尔明顿',(446,814,1088,964),50),'2026','RUN50 30'
    PANELS=[(INK,PALE),(SUN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    # the boardwalk that bends through the Christina marsh, low sun
    def art():
        o=''.join(path(f'M{x-w} {y} C{x-w*.5} {y-u} {x+w*.5} {y-u} {x+w} {y} C{x+w*.4} {y+u*.5} {x-w*.4} {y+u*.5} {x-w} {y}Z',s_) for x,y,w,u in((1180,400,420,20),(1010,340,260,18),(1390,318,230,18),(1180,262,200,15),(1480,236,130,12),(960,220,120,10)))  # long evening clouds
        o+=path(P((-20,470),(300,452),(760,470),(1100,456),(1620,474),(1620,820),(-20,820)),k)+path(P((-20,500),(1620,500),(1620,820),(-20,820)),m)
        o+=path(' '.join(wave(y,x0,x1,q,7) for y,x0,x1,q in((540,900,1330,0),(570,1080,1560,2),(530,40,420,1),(600,1260,1590,4))),s_)
        c=np.array(spline([(1130,498),(1010,520),(900,556),(960,606),(1040,650),(900,720),(560,830)]));n=len(c);w=np.linspace(0,1,n)**1.7*330+16
        L=np.stack([c[:,0]-w/2,c[:,1]],1);R_=np.stack([c[:,0]+w/2,c[:,1]],1);o+=path(P(*L,*R_[::-1]),p)
        i=4;st=3.2
        while i<n-2:
            j=int(i);t=1.2+w[j]/34;o+=path(P((L[j][0],L[j][1]-t/2),(R_[j][0],R_[j][1]-t/2),(R_[j][0],R_[j][1]+t/2),(L[j][0],L[j][1]+t/2)),k);i+=st+w[j]/42
        for x,y,H_,q in((90,800,250,-.1),(150,800,320,.05),(215,800,230,.16),(290,800,170,-.05),(1370,800,270,.08),(1435,800,350,-.06),(1500,800,240,.12),(1560,800,300,-.12)):
            tx,ty=x+H_*q,y-H_;o+=path(P(*ribbon_pts(((x,y),(x+H_*q*.4,y-H_*.5),(tx,ty)),11)),k)+path(P(*ribbon_pts(((tx-3*q,ty+80),(tx,ty+30),(tx+4*q,ty-34)),26)),k)
            o+=path(P(*ribbon_pts(((x,y),(x+34,y-H_*.35),(x+78,y-H_*.42)),13)),k)
        return o
elif state=='connecticut':
    BG,INK,PALE=(244,226,184),(28,44,84),(250,240,214);ORG,DUCK=(230,104,44),(250,190,44);b,k,p,o_,y_=map(h,(BG,INK,PALE,ORG,DUCK))
    TITLE=('康涅狄格',(48,52,868,308),INK,34);CITY,YEAR,NO=('辛斯伯里',(446,814,1088,964),50),'2026','RUN50 32'
    PANELS=[(INK,PALE),(ORG,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # Harkness Tower, a basketball for the sun, and the ducks beside the greenway
    def art():
        x,y,r=1290,330,218;o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{o_}"/><g fill="none" stroke="{k}" stroke-width="11"><path d="M{x-r} {y} H{x+r} M{x} {y-r} V{y+r} M{x-154} {y-154} C{x-60} {y-70} {x-60} {y+70} {x-154} {y+154} M{x+154} {y-154} C{x+60} {y-70} {x+60} {y+70} {x+154} {y+154}"/></g>'
        for cx,cy,q in((60,700,120),(210,690,96),(360,710,104),(520,700,110),(690,716,92),(960,716,92),(1110,700,110),(1270,716,100),(1420,700,112),(1560,704,118)):o+=f'<circle cx="{cx}" cy="{cy}" r="{q}" fill="{k}"/>'
        T=972;o+=path(P((T-74,800),(T-74,470),(T-60,470),(T-60,380),(T-44,380),(T-44,322),(T-26,322),(T-26,268),(T+26,268),(T+26,322),(T+44,322),(T+44,380),(T+60,380),(T+60,470),(T+74,470),(T+74,800)),k)
        for d,yt,yb,w in((-67,424,480,9),(67,424,480,9),(-52,340,390,8),(52,340,390,8),(-35,286,330,7),(35,286,330,7),(-20,236,276,6),(20,236,276,6),(0,214,276,8)):o+=path(P((T+d-w,yb),(T+d,yt),(T+d+w,yb)),k)
        for q in(-22,22):o+=path(arch(T+q,10,410,520),b)
        o+=path(arch(T,9,300,352),b)+path(' '.join(arch(T+q,12,580,650) for q in(-34,0,34)),b)
        o+=path(P((-20,742),(1620,742),(1620,820),(-20,820)),h((62,128,92)))
        def duck(x,y,z):
            return f'<g transform="translate({x} {y}) scale({z})"><path d="M-78 -8 C-84 -40 -60 -34 -40 -36 C-10 -40 6 -44 14 -62 C-2 -104 28 -132 58 -124 C84 -118 92 -92 84 -72 C78 -58 84 -48 88 -30 C94 10 60 34 10 34 C-44 34 -72 22 -78 -8Z" fill="{y_}" stroke="{k}" stroke-width="9" stroke-linejoin="round"/><path d="M84 -92 L118 -82 L86 -70Z" fill="{o_}" stroke="{k}" stroke-width="8" stroke-linejoin="round"/><circle cx="60" cy="-94" r="7.5" fill="{k}"/><path d="M-36 -6 C-20 14 14 14 30 -10" fill="none" stroke="{k}" stroke-width="8" stroke-linecap="round"/></g>'
        return o+duck(300,724,1.22)+duck(520,736,.92)+duck(690,742,.72)
elif state=='massachusetts':
    BG,INK,PALE=(38,84,190),(16,24,66),(248,242,226);BRICK=(206,72,54);b,k,p,r_=map(h,(BG,INK,PALE,BRICK))
    TITLE=('马萨诸塞',(48,52,868,308),PALE,34);CITY,YEAR,NO=('霍利奥克',(446,814,1088,964),50),'2026','RUN50 34'
    PANELS=[(INK,PALE),(BRICK,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the first volleyball, over a Holyoke paper mill and its canal
    def art():
        x,y,r=1250,336,226;S=f'fill="none" stroke="{k}" stroke-width="10" stroke-linecap="round"';o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p}"/>'
        g=''
        for a in(0,120,240):
            g+=f'<g transform="rotate({a} {x} {y})"><path d="M{x} {y} C{x+30} {y-90} {x+20} {y-170} {x-30} {y-224}" {S}/><path d="M{x+20} {y-62} C{x+90} {y-90} {x+150} {y-80} {x+212} {y-34}" {S}/><path d="M{x+24} {y-128} C{x+90} {y-160} {x+130} {y-156} {x+172} {y-140}" {S}/></g>'
        o+=g
        o+=path(P((-20,560),(560,560),(560,500),(700,500),(700,560),(1620,560),(1620,820),(-20,820)),r_)
        o+=path(P((150,800),(162,330),(218,330),(230,800)),r_)+path(rect(152,322,228,344),k)+path(rect(156,372,224,384),p)
        o+=path(rect(-20,548,1620,564),k)+path(rect(548,486,712,504),k)+path(P((590,486),(630,440),(670,486)),k)
        for yy in(596,664):o+=path(' '.join(arch(q,17,yy,yy+40) for q in range(30,1600,74) if not 140<q<240),k)
        o+=path(P((-20,728),(1620,728),(1620,820),(-20,820)),k)+path(' '.join(wave(yy,x0,x1,q,6) for yy,x0,x1,q in((746,60,640,0),(758,520,1120,2),(746,1040,1560,4))),p)
        return o
elif state=='minnesota':
    BG,INK,PALE=(18,58,70),(8,20,34),(236,240,214);GRN,MINT=(86,196,128),(172,226,150);b,k,p,g_,m=map(h,(BG,INK,PALE,GRN,MINT))
    TITLE=('明尼苏达',(48,52,868,308),PALE,34);CITY,YEAR,NO=('罗切斯特',(446,814,1088,964),50),'2026','RUN50 31'
    PANELS=[(INK,PALE),(GRN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    # a wolf howling at the moon, northern lights, one of ten thousand lakes
    def art():
        o=path(P(*ribbon_pts(((-60,560),(260,430),(560,470),(860,380),(1180,250),(1660,60)),120)),g_)+path(P(*ribbon_pts(((-60,640),(300,520),(620,560),(940,470),(1300,330),(1660,230)),54)),m)
        o+=f'<circle cx="1262" cy="300" r="176" fill="{p}"/>'
        for x,z in((40,1.1),(130,.85),(215,1.2),(310,.8),(390,1),(480,.72),(560,.9),(640,.66)):
            for i in range(4):o+=path(P((x-(34+i*13)*z,690-(150-i*46)*z+30*z),(x,690-(230-i*46)*z),(x+(34+i*13)*z,690-(150-i*46)*z+30*z)),k)
        o+=path(P((-20,676),(700,684),(900,664),(1040,600),(1200,560),(1380,548),(1620,590),(1620,820),(-20,820)),k)
        # wolf sitting, head thrown back
        o+=path('M1196 572 C1190 540 1204 516 1216 484 C1224 452 1224 420 1240 388 C1248 366 1240 346 1226 326 L1190 270 C1182 256 1196 250 1206 258 L1246 292 C1256 288 1264 288 1272 292 L1318 300 C1312 314 1304 322 1296 330 C1318 356 1330 392 1340 424 C1358 464 1380 492 1386 530 C1404 540 1440 532 1462 548 C1470 562 1440 572 1410 572Z',k)
        o+=path(P((-20,716),(1620,716),(1620,820),(-20,820)),b)+path(' '.join(wave(y,x0,x1,q,7) for y,x0,x1,q in((738,60,520,0),(752,420,980,2),(736,1060,1480,4),(766,1000,1400,1))),m)
        return o
elif state=='rhode-island':
    BG,INK,PALE=(48,126,176),(14,38,74),(250,246,232);SUN=(250,132,98);b,k,p,s_=map(h,(BG,INK,PALE,SUN))
    TITLE=('罗得岛',(48,52,672,308),PALE,34);CITY,YEAR,NO=('文索基特',(446,814,1088,964),50),'2026','RUN50 33'
    PANELS=[(INK,PALE),(PALE,INK),(INK,PALE)];BAND,LINE=INK,PALE
    # the Ocean State: one sailboat leaning into the wind
    def art():
        o=path(rect(792,360,848,612),p)+path(rect(792,430,848,490),s_)+path(rect(780,346,860,362),k)+path(rect(800,306,840,348),p)+path(P((792,308),(848,308),(820,268)),k)+path('M640 612 C700 570 800 566 900 580 C960 590 980 602 1000 612Z',k)  # a lighthouse on its rock
        o+=path(P((-20,610),(1620,610),(1620,820),(-20,820)),k)
        o+=path(' '.join(rect(820-w*.5,y,820+w*.5,y+8) for y,w in((628,150),(652,118),(676,132),(700,84))),s_)
        g=path('M1180 70 C1330 250 1420 440 1440 606 L1190 606Z',p)+path('M1160 130 C1080 310 1000 470 950 604 L1166 604Z',p)
        g+=path(P((1168,46),(1180,46),(1184,640),(1170,640)),k)+path('M1190 420 C1270 428 1340 428 1402 416 L1396 396 C1330 408 1270 408 1190 400Z',s_)
        g+=path('M930 632 L1480 632 C1452 690 1410 712 1350 712 L1050 712 C1000 706 950 672 930 632Z',s_)+path(P((930,632),(1480,632),(1472,650),(940,650)),p)
        o+=f'<g transform="rotate(7 1200 660)">{g}</g>'
        o+=path('M-20 716 C120 690 220 740 360 716 C500 690 600 740 740 716 C880 690 980 740 1120 716 C1260 690 1360 740 1500 716 C1560 706 1600 706 1620 712 L1620 820 L-20 820Z',b)
        o+=path(' '.join(wave(y,x0,x1,q,8) for y,x0,x1,q in((750,60,560,0),(762,640,1100,2),(748,1140,1540,4))),p)
        for x,y,z in((560,420,1),(660,372,.7),(470,480,.6)):o+=path(P(*ribbon_pts(((x-46*z,y-14*z),(x-20*z,y-22*z),(x,y)),11*z)),p)+path(P(*ribbon_pts(((x,y),(x+20*z,y-22*z),(x+46*z,y-14*z)),11*z)),p)
        return o
elif state=='atlantic-city':
    BG,INK,PALE=(24,128,104),(10,46,46),(252,240,206);RED,GLD=(232,86,72),(248,190,72);b,k,p,r_,g_=map(h,(BG,INK,PALE,RED,GLD))
    TITLE=('新泽西',(48,52,672,308),PALE,34);CITY,YEAR,NO=('大西洋城',(446,814,1088,964),50),'2026','RUN50 38'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the wheel on Steel Pier, with Lucy the elephant standing by
    def art():
        x,y,r=1200,366,270;o=f'<circle cx="{x}" cy="{y}" r="{r-20}" fill="{g_}"/>'
        o+=path(P((x-18,y),(x+18,y),(x+190,740),(x+146,740)),k)+path(P((x-18,y),(x+18,y),(x-146,740),(x-190,740)),k)
        A=[i*np.pi/8 for i in range(16)]
        o+=f'<g fill="none" stroke="{k}"><circle cx="{x}" cy="{y}" r="{r}" stroke-width="15"/><circle cx="{x}" cy="{y}" r="{r-52}" stroke-width="7"/><path stroke-width="7" d="{" ".join(f"M{x} {y} L{x+r*np.cos(a):.1f} {y+r*np.sin(a):.1f}" for a in A)}"/></g><circle cx="{x}" cy="{y}" r="34" fill="{r_}" stroke="{k}" stroke-width="10"/>'
        for i,a in enumerate(A):
            u,v=x+r*np.cos(a),y+r*np.sin(a);o+=f'<path d="M{u-24:.1f} {v+4:.1f} H{u+24:.1f} L{u+18:.1f} {v+38:.1f} H{u-18:.1f}Z" fill="{r_ if i%2 else p}" stroke="{k}" stroke-width="7" stroke-linejoin="round"/>'
        # Lucy, with the little house on her back
        g=path('M150 330 C120 330 96 300 104 262 C70 270 64 330 70 392 C72 418 46 420 40 398 C24 330 34 226 96 190 C120 150 176 140 214 158 C290 140 420 142 470 196 C500 232 500 300 494 420 L418 420 L410 326 C380 338 320 340 288 330 L280 420 L200 420 L196 330Z',k)
        g+=path('M176 176 C226 168 250 206 240 250 C230 282 196 284 180 262Z',b)+f'<circle cx="132" cy="216" r="8" fill="{p}"/>'+path('M108 268 C96 300 108 322 134 326 L138 312 C124 306 120 292 124 276Z',p)
        g+=path('M262 146 L450 146 L450 200 C400 214 312 214 262 200Z',r_)+path(rect(290,74,424,146),r_)+path(P((272,76),(357,18),(442,76)),p)+path(' '.join(arch(q,13,104,146) for q in(322,357,392)),p)
        o+=path(P((-20,700),(1620,700),(1620,820),(-20,820)),k)+f'<g transform="translate(196 320) scale(.92)">{g}</g>'
        o+=path(rect(-20,704,1620,716),p)+path(' '.join(wave(yy,x0,x1,q,7) for yy,x0,x1,q in((744,60,560,0),(758,620,1100,2),(744,1100,1540,4))),b)
        return o
elif state=='louisville':
    BG,INK,PALE=(206,98,44),(48,24,26),(252,236,204);GRASS,MANE=(44,112,96),(120,52,34);b,k,p,s_,m=map(h,(BG,INK,PALE,GRASS,MANE))
    TITLE=('肯塔基',(48,52,672,308),PALE,34);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2020','RUN50 1'
    PANELS=[(INK,PALE),(GRASS,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # a thoroughbred looking over the white plank fence of a horse farm
    def art():
        o=path('M-20 610 C260 520 560 560 820 600 C1100 640 1360 560 1620 590 L1620 820 L-20 820Z',s_)
        o+=path(P((250,590),(250,500),(300,452),(350,500),(350,590)),p)+path(P((236,508),(300,440),(364,508),(350,518),(300,464),(250,518)),k)+path(rect(284,536,316,590),k)
        # neck and head, facing left
        o+=path('M1600 830 L960 830 C972 742 996 652 1010 572 C1016 520 1000 486 974 470 C930 486 878 500 832 512 C790 524 752 518 742 488 C734 462 744 438 764 420 C812 372 862 312 906 248 C926 216 950 190 984 172 L996 92 C1024 108 1042 132 1046 160 L1066 96 C1092 118 1100 148 1094 184 C1200 212 1300 300 1372 430 C1440 550 1540 700 1600 830Z',k)
        o+=path('M1088 176 C1190 180 1300 262 1384 396 C1452 506 1548 640 1640 760 L1640 830 L1590 830 C1530 706 1448 584 1366 452 C1290 330 1200 234 1080 212Z',m)
        o+=path('M1000 156 C980 186 958 214 950 262 C976 244 1004 226 1032 196Z',m)
        o+=path('M984 172 C960 188 944 206 930 230 C900 290 842 360 790 420 C834 396 900 330 946 262 C966 232 980 206 984 172Z',p)
        o+=f'<circle cx="964" cy="296" r="15" fill="{p}"/><circle cx="960" cy="297" r="7" fill="{k}"/>'+path('M768 452 C778 442 792 444 794 456 C788 466 774 466 768 452Z',b)
        B_=f'fill="none" stroke="{s_}" stroke-width="17" stroke-linejoin="round" stroke-linecap="round"'
        o+=f'<path d="M838 338 L896 492 M1064 204 C1060 300 1040 400 986 458 M838 338 L1030 372" {B_}/><circle cx="1026" cy="372" r="17" fill="{p}"/><circle cx="894" cy="486" r="17" fill="{p}"/>'
        for y in(652,728):o+=path(rect(-20,y,1620,y+34),p)
        for x in(60,430,800,1170,1540):o+=path(P((x-22,820),(x-22,616),(x,596),(x+22,616),(x+22,820)),p)
        return o
elif state=='tulsa':
    BG,INK,PALE=(190,42,44),(38,18,32),(252,238,208);GOLD,TEAL=(246,186,62),(24,128,138);b,k,p,s_,m=map(h,(BG,INK,PALE,GOLD,TEAL))
    TITLE=('俄克拉荷马',(48,52,988,308),PALE,34);CITY,YEAR,NO=('塔尔萨',(476,814,1058,964),70),'2026','RUN50 39'
    PANELS=[(INK,PALE),(TEAL,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the Golden Driller of Tulsa, one hand on the derrick, beside old Route 66
    def art():
        S=lambda d,w,c=k:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        o=path('M-20 640 C260 600 520 622 800 640 C1100 660 1360 632 1620 612 L1620 820 L-20 820Z',k)
        # the road runs to the horizon
        o+=path(P((408,634),(436,634),(760,820),(60,820)),p)+path(P((412,634),(432,634),(724,820),(96,820)),k)
        for y0,y1 in((648,664),(684,714),(742,800)):o+=path(P((421-(y0-634)*.03,y0),(423+(y0-634)*.03,y0),(423+(y1-634)*.06,y1),(421-(y1-634)*.06,y1)),s_)
        # shield
        o+=path('M700 372 C724 388 752 388 776 368 C800 388 828 388 852 372 L880 404 C862 436 884 466 884 500 C884 556 826 574 776 604 C726 574 668 556 668 500 C668 466 690 436 672 404Z',p)+path(rect(768,596,784,700),p)
        o+=path('M704 390 C728 402 754 400 776 384 C798 400 824 402 848 390 L864 408 C848 438 868 468 868 500 C868 544 818 560 776 586 C734 560 684 544 684 500 C684 468 704 438 688 408Z',k)
        o+=f'<text x="776" y="536" font-family="Impact" font-size="124" text-anchor="middle" fill="{p}">66</text>'
        # derrick
        o+=S('M1040 790 L1092 352 M1216 790 L1164 352 M1074 500 H1182 M1056 646 H1200 M1040 790 L1200 646 M1216 790 L1056 646 L1182 500 L1092 352 M1200 646 L1074 500 L1164 352',11,p)
        o+=path(rect(1078,332,1178,356),p)
        keep_,o=o,''
        # legs, boots
        o+=path('M1272 470 L1450 470 C1462 560 1470 650 1476 752 L1390 752 C1386 670 1376 600 1360 548 C1342 610 1328 680 1318 752 L1232 752 C1240 650 1254 560 1272 470Z',s_)
        o+=path('M1230 734 L1322 734 L1322 790 L1186 790 C1186 762 1212 756 1230 750Z M1386 734 L1480 734 C1496 756 1522 762 1522 790 L1386 790Z',s_)+S('M1230 740 H1322 M1386 740 H1480',7)
        # chest and far arm on the hip
        o+=path('M1262 254 C1300 232 1340 226 1362 226 C1386 226 1428 232 1464 254 C1478 320 1462 400 1452 470 L1270 470 C1262 400 1248 320 1262 254Z',s_)
        o+=S('M1454 278 L1528 372 L1452 452',52,s_)+S('M1430 300 C1440 350 1442 400 1436 446',6)
        # near arm reaches to the top of the derrick
        o+=S('M1276 282 L1196 356 L1134 320',52,s_)+path('M1100 296 C1116 282 1150 286 1158 304 L1150 344 L1098 342Z',s_)
        o+=S('M1290 306 C1286 350 1290 390 1294 440 M1362 268 V420 M1306 330 C1326 346 1346 344 1360 330 C1376 344 1398 346 1418 330',6)
        o+=path(rect(1268,462,1454,494),k)+path(rect(1336,456,1388,500),p)+S('M1360 548 V500',6)
        # head under the hard hat
        o+=path('M1318 150 H1406 V204 C1400 238 1378 250 1362 250 C1346 250 1324 238 1318 204Z',s_)+path('M1330 240 H1394 V262 H1330Z',s_)
        o+=path('M1290 156 C1294 100 1326 74 1362 74 C1398 74 1430 100 1434 156Z',s_)+path('M1268 152 H1456 V168 H1268Z',k)+S('M1362 78 V148 M1326 92 C1318 110 1316 130 1316 148 M1398 92 C1406 110 1408 130 1408 148',5)
        o+=S('M1338 186 H1352 M1374 186 H1388 M1344 222 C1356 228 1370 228 1382 222 M1364 190 L1358 208 H1368',5)
        o=keep_+sil(o,s_)
        return o
elif state=='buckeye':
    BG,INK,PALE=(216,78,100),(54,20,50),(255,236,204);SUN,CACT=(252,166,58),(18,88,84);b,k,p,s_,m=map(h,(BG,INK,PALE,SUN,CACT))
    TITLE=('亚利桑那',(48,52,868,308),PALE,34);CITY,YEAR,NO=('巴克艾',(476,814,1058,964),70),'2026','RUN50 29'
    PANELS=[(INK,PALE),(SUN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    # the race ran down to an airfield while skydivers came down on it
    def art():
        o=path('M800 660 L846 470 L880 452 H1130 L1160 474 L1216 660Z',s_)+path(rect(868,500,1146,512),b)+path(rect(856,548,1170,560),b)  # a flat-topped mesa
        o+=path('M-20 640 L110 566 L190 588 L300 486 L372 530 L452 478 L590 588 L700 560 L812 622 L930 600 L1060 640 L1240 584 L1380 622 L1500 560 L1620 610 L1620 820 L-20 820Z',k)
        o+=path('M-20 716 C300 676 620 690 900 704 C1180 718 1420 690 1620 706 L1620 820 L-20 820Z',m)
        # skydiver
        L=lambda d,w,c:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        o+=path('M430 452 C424 372 498 330 570 336 C642 342 700 396 690 470 C668 448 640 446 622 462 C600 438 566 436 546 456 C524 432 490 430 474 450 C460 438 444 440 430 452Z',p)
        o+=path('M546 456 C540 412 552 366 570 336 C600 362 620 412 622 462 C600 438 566 436 546 456Z',s_)
        o+=L('M432 450 L542 556 L474 450 M546 456 L546 556 L622 462 M690 468 L550 556',4,p)
        o+=f'<circle cx="545" cy="560" r="12" fill="{p}"/>'+L('M545 580 V612 M545 584 L522 566 M545 584 L568 566 M545 612 L526 634 M545 612 L566 632',13,p)
        # saguaro
        T=lambda d,w:L(d,w,m)
        o+=T('M1330 820 V228',116)+T('M1330 560 H1188 V396',76)+T('M1330 486 H1482 V300',76)
        for x,y0,y1 in((1300,214,790),(1330,190,790),(1360,214,790)):o+=L(f'M{x} {y0+10} V{y1}',5,p)
        o+=L('M1188 380 V548 C1188 572 1206 566 1262 566 M1482 284 V476 C1482 498 1462 492 1398 492',5,p)
        return o
elif state=='cleveland':
    BG,INK,PALE=(164,176,186),(24,32,50),(242,240,230);AMP,STEEL=(238,106,28),(112,128,146);b,k,p,s_,m=map(h,(BG,INK,PALE,AMP,STEEL))
    TITLE=('俄亥俄',(48,52,672,308),INK,34);CITY,YEAR,NO=('克利夫兰',(472,814,1062,964),64),'2021','RUN50 2'
    PANELS=[(INK,PALE),(AMP,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        S=f'stroke="{k}" stroke-width="12" stroke-linejoin="round"';o=''
        # the guitar: neck up to the right, body behind the towers
        g=path('M-26 20 H26 V-520 H-26Z',k)+''.join(path(rect(-26,-90-i*46,26,-84-i*46),p) for i in range(9))
        g+=path('M-30 -516 C-46 -560 -40 -640 -18 -690 C10 -720 52 -706 44 -668 C36 -640 44 -600 34 -516Z',s_,S)+''.join(f'<circle cx="{-50+i*1.5}" cy="{-560-i*26}" r="10" fill="{k}"/>' for i in range(5))
        g+=path('M-34 -60 C-60 -150 -150 -150 -170 -70 C-182 -10 -132 30 -150 96 C-190 190 -120 300 0 300 C120 300 196 196 152 96 C132 34 178 0 164 -56 C146 -132 70 -120 34 -56 L34 -20 H-34Z',s_,S)
        g+=path('M-40 -10 C-90 10 -90 80 -104 130 C-100 190 -30 180 20 196 C90 204 110 150 96 100 C70 60 70 10 44 -10Z',p,S)
        g+=''.join(path(rect(-46,y,46,y+22),k) for y in(20,78,136))+path(rect(-52,196,52,226),k)+''.join(f'<path d="M{x} -500 V205" stroke="{k if abs(x)>99 else m}" stroke-width="3"/>' for x in(-15,-5,5,15))
        g+=''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{k}"/>' for x,y in((92,170),(104,214)))
        o+=f'<g transform="translate(1076 512) rotate(28) scale(.76)">{g}</g>'
        # lakefront: Key Tower, Terminal Tower, the glass pyramid of the Rock Hall
        o+=path(P((-20,800),(-20,640),(70,640),(70,590),(150,590),(150,660),(214,660),(214,470),(236,440),(262,380),(268,330),(274,380),(300,440),(322,470),(322,660),(392,660),(392,610),(476,610),(476,690),(560,690),(560,560),(578,560),(578,500),(592,500),(600,440),(606,392),(612,440),(620,500),(634,500),(634,560),(652,560),(652,680),(740,680),(740,630),(836,630),(836,700),(1620,700),(1620,800)),k)
        o+=path(P((1240,704),(1400,470),(1560,704)),p,S)+f'<path d="M1400 470 L1400 700 M1294 625 H1506 M1347 548 H1453 M1347 548 L1455 700 M1453 548 L1345 700 M1294 625 L1345 700 M1506 625 L1455 700" fill="none" stroke="{k}" stroke-width="6"/>'
        for x0,x1,y0 in((232,306,490),(572,642,580),(90,136,612),(410,462,632)):
            for yy in range(y0,770,30):o+=''.join(path(rect(xx,yy,xx+8,yy+14),s_ if (xx*7+yy*3)%5==0 else p) for xx in range(x0,x1,20))
        return o+path(' '.join(wave(y,x0,x1,q,6) for y,x0,x1,q in((736,860,1240,1),(752,1180,1580,4),(764,820,1100,2))),p)
elif state=='new-york':
    BG,INK,PALE=(26,28,38),(12,13,20),(250,238,206);TAXI,JADE=(248,190,36),(104,186,158);b,k,p,s_,j=map(h,(BG,INK,PALE,TAXI,JADE))
    TITLE=('纽约',(48,52,470,308),TAXI,34);CITY,YEAR,NO=('纽约市',(540,814,994,964),90),'2021','RUN50 3'
    PANELS=[(TAXI,INK),(JADE,INK),(TAXI,INK)];BAND,LINE=INK,PALE
    def art():
        o=''.join(path(P((1010,150),(a,-20),(c,-20)),s_) for a,c in((420,560),(690,790),(900,970),(1060,1130),(1230,1340)))  # the torch lights the sky
        # midtown: Chrysler, Empire State, the needle towers, One World Trade
        B=[(-20,70,600),(76,150,540),(262,330,570),(470,540,520),(546,620,590),(700,770,560),(776,850,620),(1370,1440,600),(1446,1500,540),(1506,1620,580)]
        o+=path(' '.join(rect(x0,y,x1,800) for x0,x1,y in B),p)
        o+=path(P((156,800),(156,500),(176,500),(176,450),(190,430),(204,370),(218,430),(232,450),(232,500),(252,500),(252,800)),p)
        o+=path(P((340,800),(340,520),(360,520),(360,440),(382,440),(382,400),(396,400),(400,330),(404,400),(418,400),(418,440),(440,440),(440,520),(462,520),(462,800)),p)
        o+=path(P((628,800),(628,470),(655,400),(660,340),(665,400),(692,470),(692,800)),p)
        g=np.random.default_rng(3)
        for x0,x1,y in B+[(340,462,530),(156,252,510),(628,692,480)]:
            for yy in range(y+22,770,30):
                for xx in range(x0+12,x1-14,20):
                    if g.random()<.62:o+=path(rect(xx,yy,xx+9,yy+14),b if g.random()<.8 else s_)
        S=f'stroke="{k}" stroke-width="9" stroke-linejoin="round"';F=f'fill="none" stroke="{k}" stroke-width="7" stroke-linecap="round"'
        # torch and raised arm
        o+=path('M968 172 C930 130 958 96 978 44 C1010 84 1032 122 1000 172Z',s_,S)+path(P((934,170),(1036,170),(1022,200),(948,200)),j,S)+path(P((966,200),(1002,200),(998,262),(976,262)),j,S)
        o+=path('M946 262 C946 240 1022 240 1022 262 L1030 300 L1082 470 L1120 560 L1010 590 C990 500 960 380 950 310Z',j,S)
        o+=f'<path d="M976 330 C990 400 1010 470 1034 540 M1006 316 C1020 380 1046 450 1074 520" {F}/>'
        # robe
        o+=path('M1044 520 C1070 458 1120 440 1180 440 C1262 440 1318 470 1338 540 L1392 820 L972 820 C980 700 1006 600 1044 520Z',j,S)
        o+=f'<path d="M1100 470 C1090 580 1056 700 1040 800 M1150 520 C1140 620 1116 720 1108 800 M1208 480 C1196 600 1176 700 1174 800 M1096 466 C1140 540 1220 560 1300 500" {F}/>'
        # tablet on the left arm
        o+=f'<g transform="rotate(14 1326 600)">'+path(rect(1262,500,1392,690),j,S)+f'<path d="M1288 548 H1366 M1288 580 H1366 M1288 612 H1340" {F}/></g>'
        o+=path('M1330 520 C1380 580 1398 660 1376 712 L1250 716 C1236 700 1246 676 1270 674 L1320 668Z',j,S)
        # neck, head, hair, crown
        o+=path(rect(1146,380,1216,456),j,S)+path('M1112 270 C1108 350 1130 416 1180 420 C1230 416 1252 350 1248 270Z',j,S)
        o+=path('M1106 262 C1086 320 1094 380 1122 410 C1122 360 1124 320 1132 290Z M1254 262 C1274 320 1266 380 1238 410 C1238 360 1236 320 1228 290Z',j,S)
        for a in(-66,-44,-22,0,22,44,66):
            q=np.radians(a);c=np.array([1180,276]);d=np.array([np.sin(q),-np.cos(q)]);n=np.array([d[1],-d[0]]);o+=path(P(c+d*58+n*13,c+d*172,c+d*58-n*13),j,S)
        o+=path('M1092 280 C1092 180 1268 180 1268 280 L1262 300 C1230 276 1130 276 1098 300Z',j,S)
        for v in range(-3,4):o+=path(rect(1180+v*21-5,238+abs(v)*3,1180+v*21+5,254+abs(v)*3),k)
        o+=f'<path d="M1138 318 H1162 M1198 318 H1222 M1180 324 V356 L1190 360 M1164 384 H1198" {F}/>'
        return o
elif state=='san-francisco':
    BG,INK,PALE=(122,186,190),(22,48,70),(246,240,224);RED,MID=(214,70,34),(84,150,160);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('加州',(48,52,470,308),INK,34);CITY,YEAR,NO=('旧金山',(540,814,994,964),90),'2022','RUN50 4'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    # the Golden Gate Bridge with Karl the fog rolling underneath
    def art():
        o=path(P((-20,560),(120,500),(260,530),(400,470),(540,540),(700,600),(700,820),(-20,820)),m)+path(P((1240,620),(1380,520),(1500,470),(1620,430),(1620,820),(1240,820)),m)
        T=((560,300,30,58),(1120,70,54,96)) # x, top, leg width, half spread
        dk=lambda x:604+(x-560)*.05
        def cable(x0,y0,x1,y1,sag,w):
            a=np.linspace(0,1,60);q=np.stack([x0+(x1-x0)*a,y0+(y1-y0)*a+sag*4*a*(1-a)],1);return q,path(ribbon(q,np.full(60,w)),r_)
        for q,c in(cable(600,316,1050,120,176,13),cable(1190,100,1660,450,50,15),cable(520,316,-40,600,28,11)):
            o+=c
            for x in np.arange(-10,1620,40):
                i=np.argmin(abs(q[:,0]-x))
                if abs(q[i,0]-x)<12 and abs(x-560)>64 and abs(x-1120)>102 and q[i,1]<dk(x)-14:o+=path(rect(x-2.5,q[i,1],x+2.5,dk(x)),r_)
        o+=path(P((-20,dk(-20)-12),(1620,dk(1620)-18),(1620,dk(1620)+22),(-20,dk(-20)+14)),r_)
        for x,y,w,s in T:
            o+=path(' '.join([rect(x-s,y,x-s+w,820),rect(x+s-w,y,x+s,820)]),r_)
            n=5;H_=dk(x)-y
            for i in range(n):
                yy=y+H_*(.04+.225*i);o+=path(rect(x-s,yy,x+s,yy+w*.62),r_)
            o+=path(' '.join(rect(xx,y-w*.4,xx+w,y+4) for xx in(x-s,x+s-w)),k)
        # fog banks
        def bank(y,seed,c,amp,step):
            g=np.random.default_rng(seed);d=f'M-40 {y}';x=-40
            while x<1660:
                w=step*(.8+.6*g.random());d+=f' a{w/2:.0f} {amp*(.8+.5*g.random()):.0f} 0 0 1 {w:.0f} {g.integers(-6,7)*0}';x+=w
            return path(d+f' L{x:.0f} 840 L-40 840Z',c)
        o+=bank(668,3,p,52,250)+bank(742,8,b,40,210)
        for x,y,w in((640,150,190),(740,196,250),(1290,300,230),(1370,346,170),(240,420,210),(170,462,150)):o+=path(f'M{x} {y} L{x+w} {y} A12 12 0 0 1 {x+w} {y+22} L{x} {y+22} A12 12 0 0 1 {x} {y}Z',p)
        for x,y,s in((820,330,26),(890,290,20),(760,380,18)):o+=path(P(*ribbon_pts(((x-s*1.6,y-s*.5),(x-s*.6,y-s*.55),(x,y),(x+s*.6,y-s*.55),(x+s*1.6,y-s*.5)),7)),k)
        return o
elif state=='indianapolis':
    BG,INK,PALE=(240,184,62),(38,34,62),(252,242,214);RED,MID=(198,72,42),(218,150,40);b,k,p,r_,m=map(h,(BG,INK,PALE,RED,MID))
    TITLE=('印第安纳',(48,52,846,300),INK,34);CITY,YEAR,NO=('印第安纳波利斯',(490,826,1044,956),72),'2022','RUN50 5'
    PANELS=[(RED,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    # the Soldiers and Sailors Monument in autumn, the statehouse dome, a race-track finish line
    def art():
        o=''
        for x,w,y in((40,150,520),(190,90,470),(760,110,470),(884,70,540),(1330,130,440),(1476,150,380)):o+=path(rect(x,y,x+w,712),m)
        # statehouse
        o+=path(' '.join([rect(300,600,740,712),rect(430,560,610,602),rect(456,500,584,562),rect(508,372,532,410),rect(517,340,523,376)]),k)
        o+=path('M446 506 C446 380 594 380 594 506Z',k)
        o+=path(' '.join([rect(x,620,x+14,696) for x in range(324,730,38)]+[rect(x,516,x+10,556) for x in range(468,576,22)]),b)
        # monument
        o+=path(P((1096,560),(1112,214),(1168,214),(1184,560)),p)
        o+=path(P((1140,214),(1168,214),(1184,560),(1140,560)),r_)
        o+=path(' '.join([rect(1100,196,1180,216),rect(1114,170,1166,198),rect(1128,144,1152,172)]),k)
        o+=path(P((1130,146),(1134,92),(1126,70),(1136,48),(1148,50),(1152,72),(1176,40),(1182,46),(1154,92),(1152,146)),k)
        o+=path(P((1086,330),(1194,330),(1200,352),(1080,352)),k)+path(P((1078,470),(1202,470),(1210,496),(1070,496)),k)
        o+=path(P((1060,560),(1220,560),(1236,616),(1044,616)),k)+path(P((1010,616),(1270,616),(1290,664),(990,664)),r_)+path(P((950,664),(1330,664),(1360,712),(920,712)),k)
        o+=path(' '.join(rect(x,524,x+12,552) for x in(1112,1134,1156)),k)
        # chequered finish line
        o+=path(rect(-20,712,1620,820),p)
        o+=path(' '.join(rect(-20+i*44,712+j*36,24+i*44,748+j*36) for j in range(3) for i in range(38) if (i+j)%2),k)
        # falling leaves
        def leaf(x,y,s,a,c):
            q=[(0,-1),(.28,-.5),(.78,-.62),(.6,-.12),(1,.2),(.42,.3),(.3,.72),(.05,.5),(.05,1.05),(-.05,1.05),(-.05,.5),(-.3,.72),(-.42,.3),(-1,.2),(-.6,-.12),(-.78,-.62),(-.28,-.5)]
            C,S_=np.cos(a),np.sin(a);return path(P(*[(x+s*(u*C-v*S_),y+s*(u*S_+v*C)) for u,v in q]),c)
        for x,y,s,a,c in((960,150,40,.4,r_),(1330,130,54,-.5,r_),(1476,260,40,.9,p),(1290,320,30,.2,k),(910,360,44,-.8,p),(700,400,34,.6,r_),(240,392,42,-.3,r_),(100,440,30,.8,p),(1010,500,28,1.2,r_),(1420,460,34,-.9,r_),(1540,130,30,.3,k)):o+=leaf(x,y,s,a,c)
        return o
else:
    BG,INK,PALE=(244,236,206),(16,62,46),(244,236,206);MID,FAR,SUN=(62,122,78),(142,176,112),(242,184,48);b,k,p,m,f_,s=map(h,(BG,INK,PALE,MID,FAR,SUN))
    TITLE=('西弗吉尼亚',(48,52,988,308),INK,30);CITY,YEAR,NO=('亨廷顿',(498,814,1036,964),90),'2023','RUN50 13'
    PANELS=[(SUN,INK),(INK,PALE),(MID,PALE)];BAND,LINE=INK,PALE
    X=np.arange(-20,1641,8);bump=lambda c,w:np.exp(-((X-c)/w)**2)
    far=520-150*bump(1500,260)-70*bump(1080,190)-60*bump(620,220)-40*bump(120,240)
    mid=585-120*bump(1640,300)-60*bump(860,230)-95*bump(300,300)
    near=640-128*bump(1230,290)-20*bump(60,300)
    hill=lambda y,c:path(P(*zip(X,y),(1640,820),(-20,820)),c)
    def art():
        o=f'<circle cx="1290" cy="330" r="150" fill="{s}"/>'+hill(far,f_)+hill(mid,m)+hill(near,k)
        r=spline([(1236,508),(1330,540),(1262,580),(1010,606),(860,650),(960,712),(1200,770),(1330,850)]);w=np.interp(np.linspace(0,1,len(r)),np.linspace(0,1,8),[8,20,32,48,70,100,140,180])
        o+=path(ribbon(r,w),p)
        for i in range(24,len(r)-6,13):
            z=slice(i,i+7);o+=path(ribbon(r[z],w[z]*.07+1),s)
        return o
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W*Q}" height="{H*Q}" viewBox="0 0 {W} {H}"><defs>
<filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="2.6" xChannelSelector="R" yChannelSelector="G"/></filter>
<clipPath id="a"><rect x="17" y="17" width="{W-34}" height="765"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="{b}"/><g clip-path="url(#a)"><g filter="url(#cut)">{art()}</g></g></svg>'''
a=np.asarray(Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert('RGB').resize((W*Q,H*Q))).astype(float).copy()
def words(txt,font,box,col,gap,fat=7):
    x0,y0,x1,y1=[v*Q for v in box];f=ImageFont.truetype(font,600);cn=ord(txt[0])>255
    if cn:f.set_variation_by_axes([900])
    g=[]
    for ch in txt:
        t=Image.new('L',(900,900));ImageDraw.Draw(t).text((100,60),ch,font=f,fill=255,stroke_width=fat if cn else 0,stroke_fill=255);g.append((t,t.getbbox()))
    if cn:g=[t.crop(q).resize((600,640)) for t,q in g]
    else:
        top=min(q[1] for t,q in g if q);bot=max(q[3] for t,q in g if q);g=[t.crop((q[0],top,q[2],bot)) if q else Image.new('L',(90,bot-top)) for t,q in g]
    row=Image.new('L',(sum(t.width for t in g)+gap*(len(g)-1),g[0].height));x=0
    for t in g:row.paste(t,(x,0));x+=t.width+gap
    v=np.asarray(row.resize((x1-x0,y1-y0),Image.LANCZOS)).astype('float32')/255;n=cv2.GaussianBlur(rnd.random(v.shape).astype('float32'),(0,0),5);n=(n-n.mean())/n.std()
    v=np.clip((cv2.GaussianBlur(v,(0,0),2)-.5+n*.05)*3.4+.5,0,1)[...,None];z=np.s_[y0:y1,x0:x1];a[z]=a[z]*(1-v)+np.array(col)*v
def R(x0,y0,x1,y1,col):a[y0*Q:y1*Q,x0*Q:x1*Q]=col
words(TITLE[0],CN,*TITLE[1:])
R(0,782,W,H,LINE)
for (x0,x1),(bg,_) in zip(((17,392),(398,1136),(1142,1583)),PANELS):R(x0,787,x1,983,bg)
words(YEAR,EN,(58,816,350,956),PANELS[0][1],22);words(CITY[0],CN,CITY[1],PANELS[1][1],CITY[2],3)
if '|' in NO: # Travel posters say what the race was instead of a station number
    u,v_=NO.split('|');split=1350 if len(u)<4 else 1416
    words(u,CN if ord(u[0])>255 else EN,(1180,820,split-12,952),PANELS[2][1],3 if ord(u[0])>255 else 16);words(v_,CN if ord(v_[0])>255 else EN,(split+12,820,1546,952),PANELS[2][1],3 if ord(v_[0])>255 else 16)
else:words(NO,EN,(1172,816,1554,956) if NO[-2]!=' ' else (1186,816,1540,956),PANELS[2][1],16)
noise=lambda sx,sy=None:(lambda n:(n-n.mean())/n.std())(cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),sx,sigmaY=sy or sx))
a0=a.copy()
if state=='san-antonio': # dry adobe: blotches, grit and worn ink
    a+=(noise(38)*5+noise(9)*3.5)[...,None];g=noise(1.9);sp=np.clip((g-2.35)*2,0,.75);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None];a+=(noise(1.2)*4)[...,None]
elif state=='nashville': # record grooves round the pick, fine press grain
    yy,xx=np.mgrid[0:782*Q,0:W*Q];r=np.hypot(xx/Q-C[0],yy/Q-C[1]);g=np.sin(r*2*np.pi/7)*3.4+np.sin(r*2*np.pi/61)*2.6
    g*=.55+.9*np.abs(np.cos(np.arctan2(yy/Q-C[1],xx/Q-C[0])*2+.5))**3;a[:782*Q]+=g[...,None]*1.25;a+=(noise(1.3)*2.4+noise(30)*2)[...,None]
elif state=='chicago': # coarse print dots, denser towards the lake
    yy,xx=np.mgrid[0:H*Q,0:W*Q];u,v=(xx+yy)/Q/9,(xx-yy)/Q/9;d=np.sin(u*np.pi)*np.sin(v*np.pi);a+=(np.clip(d*3-1.1,-1,1)*(3.2+4.2*yy/(H*Q)))[...,None]+(noise(1.3)*2.2+noise(34)*1.8)[...,None]
elif state=='st-joseph': # wrapping paper of the mail bag: short curly fibres, light and dark
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(6500):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        r_=(5+7*z)*Q;cv2.ellipse(f,(int(x),int(y)),(int(r_),int(r_*.6)),math.degrees(q),0,int(50+80*z),float(rnd.choice([17,-17,-11])),int(rnd.integers(1,4)),cv2.LINE_AA)
    a+=(f+noise(60)*3)[...,None]
elif state=='anchorage': # frost: long pale scratches and snow specks
    n=noise(1.1,16)+noise(16,1.1);a+=(n*2.2+noise(40)*2.5+noise(1.2)*1.8)[...,None];g=noise(2.2);sp=np.clip((g-2.5)*2,0,.8);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None]
elif state=='denver': # sandstone: soft sloping layers and coarse grit
    n=noise(2,40);n=cv2.warpAffine(n.astype('float32'),cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),14,1.4),(n.shape[1],n.shape[0]));a+=(n*3.2+noise(1.3)*4.2+noise(30)*2)[...,None]
elif state=='atlanta': # peach skin: dots of every size, crowding into soft clouds
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(26000):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        cv2.circle(f,(int(x),int(y)),int((1.1+2.2*rnd.random()**3)*Q*z),12 if q<4 else -11,-1,cv2.LINE_AA)
    a+=(f*(noise(50)*.45+.75).clip(.1,1.7)+noise(70)*3)[...,None]
elif state=='honolulu': # woven lauhala mat: crossed soft fibres
    a+=(noise(9,.8)*2.6+noise(.8,9)*2.6+noise(1.1)*2+noise(45)*2)[...,None]
elif state=='delaware': # weathered planks: long grain with small knots
    a+=(noise(90,1)*3.8+noise(20,.8)*2+noise(50)*2.4)[...,None]
elif state=='connecticut': # pebbled leather of a basketball
    a+=(noise(2.4)*4.2+noise(1)*1.6+noise(44)*2)[...,None]
elif state=='massachusetts': # Holyoke rag paper: soft felt marks both ways
    a+=(noise(5,1.6)*2.8+noise(1.6,5)*2.8+noise(1)*1.8+noise(50)*2.2)[...,None]
elif state=='minnesota': # night air: upright soft streaks and a few stars
    a+=(noise(1.2,70)*3.4+noise(1.1)*2.4)[...,None];g=noise(2.4);sp=np.clip((g-3.05)*2,0,.85);sp[int(420*Q):]=0;a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None]
elif state=='rhode-island': # sailcloth: a tight even weave
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];a+=((np.sin(xx*2*np.pi/7)+np.sin(yy*2*np.pi/7))*2.5+noise(.9)*2.2+noise(40)*2.4)[...,None]
elif state=='atlantic-city': # the card table: small suits in rows
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=32*Q;i_=np.floor(xx/z).astype(int);j_=np.floor(yy/z).astype(int);x_=(xx%z-z/2)/Q;y_=(yy%z-z/2)/Q;w_=(i_+j_)%2;dm=np.abs(x_)/7+np.abs(y_)/10<1;sp=(np.hypot(np.abs(x_)-4,y_-1.5)<4.6)|((np.abs(x_)/8+np.abs(y_+1)/10<1)&(y_<0))|((np.abs(x_)<1.2+np.clip(y_-5,0,9)*.5)&(y_>0)&(y_<10));a+=(np.where(w_==0,dm,sp)*13-3+noise(1)*2.5+noise(50)*2.5)[...,None]
elif state=='louisville': # oak barrel: broad upright grain, darker rings
    a+=(noise(1.4,60)*4+noise(12,90)*3+noise(1)*2.4)[...,None]
elif state=='orlando': # orange peel: small soft dimples
    n=noise(2.2);a+=(noise(.9)*2.4+noise(60)*3)[...,None]-np.clip(n-n.std()*1.1,0,None)[...,None]*5
elif state=='pittsburgh': # steel tread plate: raised lozenges set crosswise
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=30*Q;c_=(np.floor(xx/z)+np.floor(yy/z))%2;x_,y_=xx%z-z/2,yy%z-z/2;p_,q_=(x_+y_)*.707,(x_-y_)*.707;p_,q_=np.where(c_==0,p_,q_),np.where(c_==0,q_,p_);d_=(p_/(13*Q))**2+(q_/(3.6*Q))**2;a+=(17*(d_<1)*(q_<1*Q)-15*((d_<1.5)&(q_>1.2*Q))+noise(40,1)*2+noise(1)*2)[...,None]
elif state=='green-bay': # mown grass: wide light and dark stripes, fine blades
    w_=np.floor((np.arange(a.shape[1])+noise(40)*5)/92)%2;n=rnd.normal(0,1,a.shape[:2]).astype('float32');a+=(w_*5-2.5+cv2.blur(n,(1,15))*15+noise(60)*1.6)[...,None]
elif state=='grand-rapids': # glowing embers: soft warm breath, a few bright sparks
    a+=(noise(90)*3.2+rnd.normal(0,1.6,a.shape[:2]))[...,None];a+=np.clip(noise(4)-1.75,0,None)[...,None]*np.array([46,26,4],'float32')
elif state=='keene': # dry leaves: fine branching veins on rough paper
    n=rnd.normal(0,1,a.shape[:2]).astype('float32');v=np.abs(noise(26));a+=(np.clip(.06-v,0,None)*150+cv2.GaussianBlur(n,(0,0),1.1)*7+noise(70)*1.8)[...,None]
elif state=='wuhan17': # the downpour on the Yangtze bridge: long slanting threads of rain
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');f=np.zeros(yy.shape,'float32')
    for _ in range(2600):x,y,z=int(rnd.integers(-200,W*Q+200)),int(rnd.integers(-200,H*Q)),rnd.uniform(28,110)*Q;cv2.line(f,(x,y),(int(x-z*.3),int(y+z)),float(rnd.choice([15,-11,9])),int(rnd.integers(2,5)),cv2.LINE_AA)
    a+=(f+noise(60)*3+noise(1)*1.5)[...,None]
elif state=='changzhi17': # clay baked dry by the sun: cells with fine cracks between them
    hh,ww=a.shape[0]//2,a.shape[1]//2;s_=23*Q/2;gy,gx=np.mgrid[:hh,:ww].astype('float32');c1=np.full((hh,ww),1e9,'float32');c2=c1.copy();ci=np.zeros((hh,ww),'float32')
    jx,jy,jt=(rnd.uniform(0,1,(200,300)).astype('float32') for _ in range(3));iy,ix=(gy//(3*s_)).astype(int),(gx//(3*s_)).astype(int)
    for v in(-1,0,1):
        for u in(-1,0,1):
            r_,q_=(iy+v)%200,(ix+u)%300;d_=np.hypot((ix+u+jx[r_,q_])*3*s_-gx,(iy+v+jy[r_,q_])*3*s_-gy);n_=d_<c1;c2=np.where(n_,c1,np.minimum(c2,d_));ci=np.where(n_,jt[r_,q_],ci);c1=np.where(n_,d_,c1)
    a+=(cv2.resize((ci-.5)*7-11*(c2-c1<1.5*Q/2),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)+noise(1)*2.4+noise(60)*2)[...,None]
elif state=='wuhan18': # running-shirt mesh: round holes in staggered rows
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=15*Q;r_=np.floor(yy/(z*.87));x_=(xx+(r_%2)*z/2)%z-z/2;y_=yy%(z*.87)-z*.43;d_=np.hypot(x_,y_);a+=(-15*(d_<z*.25)+9*((d_>z*.25)&(d_<z*.36)&(y_>0))+noise(60)*3)[...,None]
elif state=='xian': # grey city-wall brick: long flat courses, worn joints
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]/Q;rw=np.floor(yy/24);j=np.minimum(yy%24,24-yy%24);v=(xx+(rw%2)*36)%72;v=np.minimum(v,72-v);a+=(-np.clip(1.6-np.minimum(j,v),0,1.6)*(3.6+noise(40)*2)+noise(1)*2.6+noise(40)*2.6)[...,None]
elif state=='lanzhou': # loess: fine wind-laid dust in soft level beds
    a+=(noise(70,5)*3.4+noise(1)*3+noise(50)*2.2)[...,None]
elif state=='wuxi': # loose Jiangnan silk: fine threads both ways, soft uneven dye
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]/Q
    a+=(1.8*np.sin(xx*1.55+noise(18)*.8)+1.8*np.sin(yy*1.55+noise(18)*.8)+noise(1.1)*2.2+noise(60)*3.2)[...,None]
elif state=='xiamen': # sea silk: long soft ripples
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]/Q
    a+=(3.4*np.sin(yy/5.2+2.2*np.sin(xx/90)+1.6*noise(30))+noise(1.2)*2.6+noise(50)*2.6)[...,None]
elif state=='harbin18': # flour on a board: loose drifts of fine powder, thicker in places
    f=np.zeros(a.shape[:2],'float32');d_=np.clip(noise(46)+.3,0,2.4)
    for _ in range(9000):
        x,y=int(rnd.integers(0,W*Q)),int(rnd.integers(0,H*Q))
        if rnd.random()<d_[y,x]/2:cv2.circle(f,(x,y),int(rnd.uniform(.5,2.3)*Q),float(rnd.uniform(14,34)),-1,cv2.LINE_AA)
    a+=(f+d_*5-6+noise(1)*1.6)[...,None]
elif state=='harbin17': # cobbles of Central Street: a very soft grid of small rounded stones
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]/Q;rw=np.floor(yy/21);u=np.minimum(np.abs((xx+rw%2*17)%34-17),17);v=np.abs(yy%21-10.5)
    a+=((-5*(u>14.6)-5*(v>8.6))*(.5+.5*(noise(18)>0))+noise(1.3)*2.4+noise(44)*2.6)[...,None]
elif state=='hefei17': # tissue paper folded and opened again: a few straight soft creases and fine fibres
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];f_=noise(1.1)*3
    for c_,s_,o_ in((1,.18,210),(1,.18,760),(1,.18,1290),(-.2,1,260),(-.2,1,640),(.7,.7,900),(-.7,.7,-120)):
        d_=(xx*c_+yy*s_)/Q-o_;f_=f_+np.exp(-(d_/2.2)**2)*8-np.exp(-((d_-6)/7)**2)*6
    a+=(f_+noise(40)*2.4)[...,None]
elif state=='ordos17': # sand combed by the wind: soft uneven ripples that bend
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];w_=noise(70)*16+noise(26)*4;r_=np.sin((yy*1.0+xx*.22+w_*Q)*2*np.pi/(13*Q));a+=(r_*3.4+np.clip(r_-.7,0,1)*9+noise(.9)*3+noise(60)*2)[...,None]
elif state=='yuanan': # rape blossom: four-petal flowers scattered everywhere
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(760):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        z*=10.5*Q;c_=float(rnd.choice([15,11,-10]))
        for k_ in range(4):cv2.ellipse(f,(int(x+z*.62*math.cos(q+k_*1.571)),int(y+z*.62*math.sin(q+k_*1.571))),(int(z*.56),int(z*.36)),math.degrees(q+k_*1.571),0,360,c_,-1,cv2.LINE_AA)
        cv2.circle(f,(int(x),int(y)),max(2,int(z*.2)),-c_,-1,cv2.LINE_AA)
    a+=(f+noise(60)*2.5+noise(1)*1.5)[...,None]
elif state=='guangan': # a woodblock print: long uneven grain and dry ink
    g=noise(2.2,46);a+=(noise(3,70)*3.6+noise(1)*2.6)[...,None];sp=np.clip((g-2.0)*1.5,0,.34);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None]
elif state=='yichang': # river ripples: level waves that bend a little
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');f=np.sin((yy+np.sin(xx/(46*Q))*5*Q+noise(60)*6)/(3.1*Q));a+=(np.clip(f,.2,1)*5-3+noise(1)*2.2+noise(50)*2)[...,None]
elif state=='changsha': # rain on a window: round beads with a bright edge
    rng=np.random.default_rng(99);hi_=Image.new('L',(a.shape[1],a.shape[0]),0);d=ImageDraw.Draw(hi_);lo_=Image.new('L',hi_.size,0);e=ImageDraw.Draw(lo_)
    for _ in range(1500):
        x,y,z=rng.uniform(0,a.shape[1]),rng.uniform(0,a.shape[0]),rng.uniform(1.2,4.2)*Q;d.arc((x-z,y-z*1.2,x+z,y+z*1.2),150,300,fill=255,width=max(2,int(z*.3)));e.arc((x-z,y-z*1.2,x+z,y+z*1.2),-20,120,fill=255,width=max(2,int(z*.3)))
    f=np.asarray(hi_,'float32')/255*17-np.asarray(lo_,'float32')/255*13;a+=(f+noise(1)*2.2+noise(60)*2.6)[...,None]
elif state=='hongkong': # the small square tiles of an MTR station wall
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];z=26*Q;r_,c_=yy//z,xx//z;e_=(yy%z<1.5*Q)|(xx%z<1.5*Q);f=rnd.normal(0,3.4,(200,200))[r_%200,c_%200]+3*((yy%z<4*Q)&~e_)-8*e_
    a+=(f+noise(1)*2+noise(20)*1.6)[...,None]
elif state=='guilin': # split bamboo: upright strips, a lighter ridge in each and a joint here and there
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];c_=xx//(30*Q);u=(xx%(30*Q))/(30*Q);of=rnd.integers(0,260*Q,200)[c_%200];jn=((yy+of)%(260*Q))<2.4*Q;f=5*np.sin(u*np.pi)-3-7*(u<.05)+rnd.normal(0,2.2,200)[c_%200]-9*jn
    a+=(f+noise(1)*2.4+noise(22)*2)[...,None]
elif state=='xiangyang': # rows of armour plates from the Three Kingdoms, each laid over the next, two rivets on top
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z,hh=24*Q,38*Q;r_=np.floor(yy/hh).astype(int);x_=(xx+(r_%2)*z/2);c_=np.floor(x_/z).astype(int);u,v=x_%z,yy%hh;rv=np.minimum(np.hypot(u-z*.3,v-7*Q),np.hypot(u-z*.7,v-7*Q))<1.9*Q;a+=(rnd.normal(0,3.5,(200,200))[r_%200,c_%200]+(.5-v/hh)*13-17*(u<1.4*Q)-20*(v>hh-2.2*Q)+18*rv+noise(1)*2)[...,None]
elif state=='harbin26': # river ice: thin pale cracks running through the ink
    c_=noise(70);e_=noise(44);a+=(noise(1)*2.2+noise(30)*1.8)[...,None]+(((np.abs(c_)<.016)|(np.abs(e_)<.01))*15)[...,None]
elif state=='xining': # crystals of the salt lake: small cubes, one face lit
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(2000):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        r_=(2.5+8*rnd.random()**2)*Q;u=np.array([(math.cos(q+k_*1.571)*r_+x,math.sin(q+k_*1.571)*r_+y) for k_ in range(4)],np.int32);cv2.fillPoly(f,[u],17,cv2.LINE_AA);cv2.fillPoly(f,[u[[0,1,2]]],-7,cv2.LINE_AA)
    a+=(f+noise(50)*3+noise(1)*1.5)[...,None]
elif state=='lhasa': # limewash poured down a wall: broad vertical runs, chalk grain
    c_=noise(26)[:1]*3.4+noise(7)[:1]*1.6;a+=(np.repeat(c_,a.shape[0],0)*(.7+.3*np.clip(noise(120),-1,1))+noise(1)*2.6+noise(60)*2)[...,None]
elif state=='chuxiong': # Yi embroidery: a fine grid of cross-stitches on cloth
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];s_=11;u_=np.abs((xx%s_)-s_/2);v_=np.abs((yy%s_)-s_/2);a+=(np.clip(1.5-np.abs(u_-v_),0,None)*5.2-np.clip(u_+v_-8.5,0,None)*5+noise(1)*2+noise(70)*2.6)[...,None]
elif state=='liupanshui': # wax-resist cloth: pale cracks where the wax broke, soft dye
    v=np.abs(noise(34));w_=np.abs(noise(15));a+=(np.clip(.045-v,0,None)*420+np.clip(.03-w_,0,None)*170+noise(1)*2.2+noise(80)*3)[...,None]
elif state=='baton-rouge': # still swamp water: long flat ripples on soft paper
    yy=np.arange(a.shape[0],dtype='float32')[:,None];n=rnd.normal(0,1,a.shape[:2]).astype('float32');w=np.sin(yy/4.6+noise(90)*3.2);a+=(np.clip(w-.72,0,None)*13+cv2.GaussianBlur(n,(0,0),1.2)*7+noise(60)*1.6)[...,None]
elif state=='roanoke': # trail map: thin contour lines on soft paper, like the print on the race shirt
    q=noise(150)*4;v=np.abs(q-np.round(q));n=rnd.normal(0,1,a.shape[:2]).astype('float32');a+=(-np.clip(.05-v,0,None)*190+cv2.GaussianBlur(n,(0,0),1.2)*6+noise(70)*1.4)[...,None]
elif state=='fargo': # flannel shirt of the cold north: wide soft bands both ways, a fine twill
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');per=150*Q;s=lambda v:(np.clip(np.sin(v*2*np.pi/per)*6,-1,1));a+=(s(xx)*3.2+s(yy)*3.2+np.sin((xx+yy)*2*np.pi/(7*Q))*2.6+noise(1.2)*2.2)[...,None]
elif state=='el-dorado': # loose gravel: small rounded stones, each with its own shade, over soft dust
    rr=np.random.default_rng(2626);st=Image.new('L',(a.shape[1]//2,a.shape[0]//2),128);sd=ImageDraw.Draw(st)
    for x,y,z,v in zip(rr.integers(0,st.width,5200),rr.integers(0,st.height,5200),rr.uniform(1.2,4.6,5200)*Q/2,rr.integers(92,166,5200)):sd.ellipse((x-z*1.3,y-z,x+z*1.3,y+z),fill=int(v))
    a+=((np.asarray(st.resize((a.shape[1],a.shape[0]),Image.BICUBIC),'float32')-128)*.24+noise(1.3)*2.4+noise(24)*2.2)[...,None]
elif state=='mad-river': # Vermont quilt: soft square patches, each a touch lighter or darker, with a dashed row of stitches on the seams
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');per=100*Q;rr=np.random.default_rng(2727).uniform(-4.5,4.5,(a.shape[0]//per+2,a.shape[1]//per+2))
    a+=rr[(yy//per).astype(int),(xx//per).astype(int)][...,None];e=lambda u,v:((np.abs(u%per-per/2)>per/2-1.5*Q)&(v%(12*Q)<7*Q)).astype('float32')
    a+=(-16*np.maximum(e(xx,yy),e(yy,xx))+np.sin(xx*2*np.pi/(4*Q))*1.3+np.sin(yy*2*np.pi/(4*Q))*1.3+noise(1.2)*2.2)[...,None]
elif state=='hatfield': # old feed sack: a coarse over-and-under weave, a few thicker threads
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');c=8*Q;u=((xx//c).astype(int)+(yy//c).astype(int))%2;rr=np.random.default_rng(101);tv=rr.normal(0,2.6,a.shape[1]//c+2)[(xx//c).astype(int)];th=rr.normal(0,2.6,a.shape[0]//c+2)[(yy//c).astype(int)]
    a+=(np.where(u==0,np.sin(xx*np.pi/c)**2*9+tv,np.sin(yy*np.pi/c)**2*9+th)-5+noise(1.1)*2)[...,None]
elif state=='derby21': # a wet road: rings where the drops land, over a fine grit
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');rr=np.random.default_rng(2121);f=np.zeros(a.shape[:2],'float32')
    for _ in range(260):
        cx,cy,rad=rr.uniform(0,a.shape[1]),rr.uniform(0,a.shape[0]),rr.uniform(10,34)*Q;x0,x1,y0,y1=int(max(cx-rad,0)),int(min(cx+rad,a.shape[1])),int(max(cy-rad,0)),int(min(cy+rad,a.shape[0]));u=np.hypot(xx[y0:y1,x0:x1]-cx,(yy[y0:y1,x0:x1]-cy)*1.5);f[y0:y1,x0:x1]+=np.where(u<rad,np.sin(u/(2.6*Q))*6*(1-u/rad),0)
    a+=(f+noise(1)*3.4)[...,None]
elif state=='derby23': # a dirt track: horseshoe prints over a soft grit
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');rr=np.random.default_rng(2323);f=np.zeros(a.shape[:2],'float32')
    for _ in range(150):
        cx,cy,rad,t0=rr.uniform(0,a.shape[1]),rr.uniform(0,a.shape[0]),rr.uniform(13,22)*Q,rr.uniform(-.7,.7);m=int(rad*1.5);x0,x1,y0,y1=int(max(cx-m,0)),int(min(cx+m,a.shape[1])),int(max(cy-m,0)),int(min(cy+m,a.shape[0]));dx,dy=xx[y0:y1,x0:x1]-cx,yy[y0:y1,x0:x1]-cy;u=dx*np.cos(t0)+dy*np.sin(t0);v=(dy*np.cos(t0)-dx*np.sin(t0))*.84;f[y0:y1,x0:x1]-=np.where((abs(np.hypot(u,v)-rad*.8)<rad*.17)&~((v>rad*.3)&(abs(u)<rad*.5)),9,0)
    a+=(f+noise(1)*3.2)[...,None]
elif state=='derby24': # balloon cloth: ripstop threads on the slant
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');u,v=(xx+yy)/(15*Q),(xx-yy)/(15*Q);f=-np.where((u%1<.1)|(v%1<.1),5.5,0)-np.where((u%6<.16)|(v%6<.16),5,0)
    a+=(f+noise(1)*2.8+noise(40)*2.6)[...,None]
elif state=='derby25': # cake crumbs: soft round pores and a little sugar
    rng=np.random.default_rng(50);f=np.zeros(a.shape[:2],'float32');yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32')
    m=Image.new('L',(a.shape[1],a.shape[0]),0);d=ImageDraw.Draw(m);m2=Image.new('L',m.size,0);d2=ImageDraw.Draw(m2)
    for _ in range(5200):
        x,y,z=rng.uniform(0,a.shape[1]),rng.uniform(0,a.shape[0]),rng.uniform(.8,3.4)*Q;d.ellipse((x-z,y-z*.8,x+z,y+z*.8),fill=int(rng.uniform(90,255)))
    for _ in range(1500):
        x,y,z=rng.uniform(0,a.shape[1]),rng.uniform(0,a.shape[0]),rng.uniform(.6,1.4)*Q;d2.rectangle((x-z,y-z,x+z,y+z),fill=255)
    f=-np.asarray(m.filter(ImageFilter.GaussianBlur(.7*Q)),'float32')/255*9+np.asarray(m2,'float32')/255*9
    a+=(f+noise(1)*2.4+noise(30)*2.4)[...,None]
elif state=='louisville24': # parchment of a diploma: soft blotches and fine laid lines
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');f=np.sin(yy/(1.9*Q))*1.5-np.where((xx/(46*Q))%1<.03,4,0)
    a+=(f+noise(60)*6+noise(14)*3+noise(1)*2.2)[...,None]
elif state=='cincinnati': # rain running down a window: thin slanted streaks and small drops
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');u=(xx+yy*.34)/Q;f=np.where((u%27<.9)&(np.sin(yy/(61*Q)+np.floor(u/27)*2.4)>.1),8,0)
    dx=(xx/Q)%53-26;dy=((yy/Q)+np.floor(xx/Q/53)*31)%71-35;f=f+np.where(dx**2+dy**2*.6<9,7,0)
    a+=(f+noise(70)*4+noise(1)*2)[...,None]
elif state=='greer': # sunlit asphalt: coarse light and dark grains, soft sun patches
    a+=(np.clip(noise(3)-1.05,0,None)*13-np.clip(noise(5)-1.15,0,None)*15+noise(70)*2.4)[...,None]
elif state=='little-rock': # chipped stone: flat facets with fine cracks between them
    f=np.floor(noise(60)*2.2+noise(24)*.9);e=np.abs(np.diff(f,axis=0,prepend=f[:1]))+np.abs(np.diff(f,axis=1,prepend=f[:,:1]));a+=(f*1.9+noise(1)*3-np.clip(e,0,1)*9)[...,None]
elif state=='oak-island': # salt air: soft pale blooms with a darker rim, fine sand grain
    a+=(noise(1)*3+noise(44)*2.4)[...,None];g=noise(13);rim=np.exp(-((g-1.25)/.16)**2);a+=(rim*-7+np.clip((g-1.3)*3,0,1)*8)[...,None]
elif state=='miami': # terrazzo floor of the old beach hotels: scattered chips
    a+=(noise(1)*2.4+noise(50)*2.2)[...,None]
    for c,q in(((255,246,228),2.9),((240,120,150),3.1),((70,150,140),3.1)):
        g=noise(3.2);sp=np.clip((g-q)*5,0,.5);a=a*(1-sp[...,None])+np.array(c)*sp[...,None]
elif state=='huntsville': # rocket skin: rolled metal with seams and rivets
    a+=(noise(1,30)*2.6+noise(.9)*2.6+noise(50)*3)[...,None];m=np.zeros((H,W),'float32')
    for x in range(200,W,200):
        m[17:782,x:x+2]=1
        for y in range(40,780,37):cv2.circle(m,(x+12,y),3,.9,-1)
    for y in(262,522):m[y:y+2,17:W-17]=1
    a-=(cv2.resize(m,(W*Q,H*Q))*9)[...,None]
elif state=='omaha': # dry corn husk: long uneven fibres
    a+=(noise(1,24)*3+noise(6,60)*3+noise(.9)*2.6)[...,None]
elif state=='maine': # birch bark: short level dashes
    a+=(noise(1.2)*2.6+noise(40)*2)[...,None];g=noise(11,.9);sp=np.clip((g-2.5)*1.4,0,.35);a=a*(1-sp[...,None])+np.array((120,140,120))*sp[...,None]
elif state=='tulsa': # old asphalt: pale chips of stone and long tar-filled cracks
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(5200):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        r_=(1.2+3.4*rnd.random()**2)*Q;cv2.fillPoly(f,[np.array([(x+r_*math.cos(q+k_*1.26)*rnd.uniform(.6,1.2),y+r_*math.sin(q+k_*1.26)*rnd.uniform(.6,1.2)) for k_ in range(5)],np.int32)],float(rnd.choice([22,13,-14])),cv2.LINE_AA)
    n=noise(85);a+=(f-22*(np.abs(n-.1)<.016)+noise(1)*2.5)[...,None]
elif state=='buckeye': # wind ripples on sand
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];w_=noise(60)*5+noise(140)*9;a+=(np.sin((yy+xx*.12+w_*2.2)*2*np.pi/15)*2.6+noise(.8)*3.6+noise(40)*2)[...,None]
elif state=='cleveland': # brushed steel: long level scratches
    a+=(noise(60,.7)*4.6+noise(9,.7)*2.2+noise(45)*2.2)[...,None]
elif state=='new-york': # a lamp grid like the Times Square screens
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];a+=(((np.cos(xx*2*np.pi/6)+np.cos(yy*2*np.pi/6))*3.4)+noise(.8)*3+noise(30)*3)[...,None]
elif state=='san-francisco': # fog: long soft drifts over a fine salt grain
    a+=(noise(80,6)*4+noise(.8)*4+noise(3,.8)*1.6)[...,None]
elif state=='indianapolis': # Indiana limestone: fine sand with small shell flecks
    n=noise(2.6);a+=(noise(.7)*4+noise(70)*4)[...,None]-np.clip(n-n.std()*1.9,0,None)[...,None]*9
elif state=='guiyang': # thin slabs of slate stacked like the Fanjing rock: a lit top and a dark foot on each
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');v=(yy+noise(90,8)*9*Q)/(13*Q);r_=np.floor(v).astype(int);u=v-r_;a+=(rnd.normal(0,6,900)[r_%900]+7*(u<.16)-11*(u>.86)+noise(20,1)*2)[...,None]
elif state=='haikou': # old arcade plaster, flaking: patches with a thin shadow at the edge
    n=noise(15*Q)+noise(5*Q)*.45;e_=np.abs(n-.75);a+=(9*(n>.75)-16*(e_<.045)+noise(1)*3+noise(60)*3)[...,None]
elif state=='wuhan19': # sesame: seeds tipped over the whole sheet
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(1900):
        x,y,z,q=float(rnd.uniform(0,W*Q)),float(rnd.uniform(0,H*Q)),float(rnd.uniform(.7,1.3)),float(rnd.uniform(0,6.28))
        cv2.ellipse(f,(int(x),int(y)),(int(6.4*Q*z),int(3.3*Q*z)),math.degrees(q),0,360,float(rnd.choice([17,12,-13])),-1,cv2.LINE_AA);cv2.ellipse(f,(int(x),int(y)),(int(6.4*Q*z),int(3.3*Q*z)),math.degrees(q),0,170,-16,2,cv2.LINE_AA)
    a+=(f+noise(60)*3+noise(1)*1.8)[...,None]
elif state=='dalian': # fishing net drying over sand: knotted diamonds
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');x_=xx+noise(40)*3*Q;y_=yy*1.25+noise(40)*3*Q;z=34*Q;p_,q_=(x_+y_)%z,(x_-y_)%z;d_=np.minimum(np.minimum(p_,z-p_),np.minimum(q_,z-q_));kn=np.maximum(np.minimum(p_,z-p_),np.minimum(q_,z-q_));a+=(-19*(d_<1.1*Q)-22*(kn<3.2*Q)+noise(1)*4.5+noise(50)*3)[...,None]
elif state=='beijing': # dry brush: broad slanting strokes of a nearly empty brush
    n=cv2.warpAffine(noise(150,1.3),cv2.getRotationMatrix2D((W,H),24,1.35),(W*Q,H*Q),borderMode=cv2.BORDER_REFLECT);a+=(np.clip(n,-1.6,2.4)*7+noise(60)*3)[...,None]
elif state=='harbin19': # snow coming down: soft flakes of every size
    f=np.zeros(a.shape[:2],'float32')
    for _ in range(1500):x,y,z=rnd.integers(0,W*Q),rnd.integers(0,H*Q),rnd.uniform(1,5.2)*Q;cv2.circle(f,(int(x),int(y)),int(z),float(rnd.uniform(9,26)),-1,cv2.LINE_AA)
    a+=(cv2.GaussianBlur(f,(0,0),1.3*Q)-2+noise(50)*3+noise(1)*1.5)[...,None]
elif state=='hangzhou': # rings spreading on the lake
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');f=np.zeros(yy.shape,'float32')
    for cx,cy,r_ in((300,560,330),(760,250,300),(1250,620,420),(1500,130,300),(60,60,260),(880,900,300)):d_=np.hypot(xx-cx*Q,(yy-cy*Q)*1.25);f+=np.sin(d_/(3.1*Q))*np.clip(1-d_/(r_*Q),0,1)**.6*8
    a+=(f+noise(1)*1.8)[...,None]
elif state=='shanghai': # a glass curtain wall on the slant, every pane catching its own light
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');u=xx+yy*.22;v=yy-xx*.1;p_,q_=54*Q,30*Q;a+=(rnd.normal(0,6.5,(300,300))[(v//q_).astype(int)%300,(u//p_).astype(int)%300]-15*((u%p_<1.5*Q)|(v%q_<1.5*Q))+noise(1)*1.5)[...,None]
elif state=='ningbo': # tyre tread: rows of chevrons
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=46*Q;x_=np.abs(xx%z-z/2);v=(yy+x_*.9)%(17*Q);a+=(12*(v<7*Q)*(x_>2.5*Q)*(x_<20*Q)-9*(x_>21.2*Q)+noise(1)*2.5+noise(60)*3-3)[...,None]
elif state=='singapore': # shophouse floor tiles: a four-petal flower in each square
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=50*Q;x_,y_=xx%z-z/2,yy%z-z/2;r_=np.hypot(x_,y_)/(z/2);th=np.arctan2(y_,x_);f=13*(r_<.78*np.abs(np.cos(2*th))**.6)-10*(r_<.16)+9*((np.hypot(np.abs(x_)-z/2,np.abs(y_)-z/2)/(z/2)<.3))-13*((xx%z<1.3*Q)|(yy%z<1.3*Q));a+=(f*.8-2+noise(1)*2.2+noise(50)*2.5)[...,None]
elif state=='bangkok': # broken-porcelain mosaic of Wat Arun: small triangles, a few bright ones
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=22*Q;u,v=xx/z,yy/z;i_,j_=np.floor(u).astype(int),np.floor(v).astype(int);w_=((u-i_)+(v-j_)>1).astype(int);s_=rnd.normal(0,7.5,(200,200,2));s_[rnd.random(s_.shape)>.95]+=22;g=np.minimum(np.minimum(u-i_,v-j_),np.abs((u-i_)+(v-j_)-1)*.7);a+=(s_[j_%200,i_%200,w_]-11*(g<.05)+noise(1)*1.8)[...,None]
elif state=='mexico': # a woven blanket: zigzag rows between plain bands
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');z=(np.abs((xx/(28*Q))%2-1)*16*Q);b_=(yy//(78*Q))%2;f=np.where(b_==0,np.where(((yy+z)%(20*Q))<9*Q,9,-6),np.where((yy%(13*Q))<4*Q,-8,3));a+=(f+((yy//Q)%3<1.2)*-4+noise(6,.8)*3)[...,None]
elif state=='pisa': # Carrara marble: long drifting veins
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');n=(xx*.55+yy)/(70*Q)+noise(70)*.75+noise(18)*.16;f=np.exp(-np.abs(np.sin(n*np.pi))*15)*-25+np.exp(-np.abs(np.sin(n*2.3+1))*26)*-12;a+=(f+noise(40)*3.5+noise(1)*1.2+3)[...,None]
else: # laid paper: long fibres, clean ink
    a+=(noise(26,.9)*3.2+noise(.9,20)*1.8+noise(1.4)*2.2)[...,None]
# No two posters may look like the same cloth (user 2027-01-02: "所有的纹理都一样了"): a faint surface is brought up until it still shows on a small cover.
g=a-a0;lo=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5),(g.shape[1],g.shape[0]));hi=g-lo;s=float(cv2.resize(hi,(W*5//8,H*5//8),interpolation=cv2.INTER_AREA).std());a=a0+lo*min(1.3,max(1,4.5/s))+hi*min(3.4,max(1,4.5/s));print(state,round(s,1))
for x0,y0,x1,y1 in((12,12,W-12,17),(12,12,17,983),(W-17,12,W-12,983)):R(x0,y0,x1,y1,LINE)
for x0,y0,x1,y1 in((0,0,W,12),(0,0,12,H),(W-12,0,W,H),(0,988,W,H)):R(x0,y0,x1,y1,BAND)
R(12,983,W-12,988,LINE)
Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W,H),Image.LANCZOS).save(out)
