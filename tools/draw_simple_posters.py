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
  yuanan         spring sky blue, silk threads: one long orange silk comes down from the hills and turns into the road through the rapeseed, a striped balloon; no runners
  wuhan17        cobalt, wet steel plate: one huge yellow umbrella over the Yellow Crane Tower, the TV tower and the truss bridge, rain all round; no runners
  hefei17        ochre, folded tissue paper, flat shapes without outlines: a red sun with a crayfish cut out of it, a low row of white Huizhou houses and dark Chaohu lake; no runners
  ordos17        dusk violet, wind ripples of sand: half a watermelon for a moon over orange dunes, a camel train, a lit yurt, the gold stars of the medal; no runners
  changzhi17     race-shirt lime, sun-baked clay cells: the Shangdang gate before a huge orange sun, a loaded horse cart on the long climb, an ice lolly melting; no runners
  guangan        lacquer red, rough woodblock: a black cat and a white cat on a wall before the misty hills
  yichang        mint green, river ripples: the painted Qingjiang boat between gorge walls, the Yangtze bridge behind
  changsha       rainy violet, drops on glass: a huge orange over Orange Isle and the Xiang river bridge
  hongkong       neon pink, subway mosaic tiles: a red-sailed junk crossing Victoria Harbour, a big yellow moon, skyline and wheel; no runners
  guilin         tomato red, split-bamboo strips: Elephant Trunk Hill drinking from the river, a pagoda on its back, an egg-yolk sun and a raft; no runners
  xiangyang      jade green, old city-wall brick: a swordsman in a wide hat and red cape on his box, the gate tower; no runners
  harbin26       lilac river ice: snowflake wheel, opera house, old iron bridge, a red sausage and a mug of kvass
  xining         sunset-yellow salt print: a mirror lake, pink train, salt camel, wide hat and red shoe covers
  lhasa          cobalt limewash: the Potala under prayer flags, a green train and somebody wiping its window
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
state,out=sys.argv[1:3];rnd=np.random.default_rng({"san-antonio":14,"miami":1528,"oak-island":1616,"little-rock":1717,"greer":1818,"cincinnati":1104,"xiangyang":2424,"guilin":2525,"hongkong":2626,"yuanan":101,"wuhan17":202,"changzhi17":404,"ordos17":505,"hefei17":303,"guangan":707,"yichang":808,"changsha":909,"louisville24":1103,"derby25":2505,"derby24":2404,"derby23":2303,"derby21":2101,"hatfield":101,"mad-river":2727,"el-dorado":2626,"fargo":2525,"roanoke":2424,"baton-rouge":2323,"keene":2222,"liupanshui":2727,"chuxiong":2828,"lhasa":2929,"xining":3030,"harbin26":3131,"grand-rapids":2121,"green-bay":2020,"pittsburgh":1919,"orlando":15,"huntsville":28,"tulsa":39,"buckeye":29,"nashville":12,"chicago":11,"st-joseph":10,"anchorage":9,"denver":8,"atlanta":7,"honolulu":6,"indianapolis":5,"san-francisco":4,"new-york":3,"cleveland":2,"delaware":21,"connecticut":22,"massachusetts":23,"minnesota":24,"rhode-island":25,"atlantic-city":26,"louisville":27,"omaha":36,"maine":35}.get(state,13))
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

if state=='san-antonio':
    BG,INK,PALE=(203,86,50),(50,24,30),(250,232,198);b,k,p=map(h,(BG,INK,PALE))
    TITLE=('德克萨斯',(48,52,868,308),PALE,34);CITY,YEAR,NO=('圣安东尼奥',(446,814,1088,964),50),'2023','RUN50 14'
    PANELS=[(INK,PALE),(PALE,INK),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=f'<circle cx="1352" cy="232" r="182" fill="{p}"/>'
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
        # a pickle running across
        o+=rb([(640,520),(612,556),(580,552)],20,16,pk)+rb([(672,520),(704,548),(700,574)],20,16,pk)+rb([(626,440),(588,462),(578,432)],15,12,pk)+rb([(690,440),(726,458),(748,432)],15,12,pk)
        o+=f'<g transform="rotate(8 658 420)"><rect x="606" y="300" width="104" height="236" rx="52" fill="{pk}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{lg}"/>' for x,y in((630,350),(688,352),(634,430),(686,442),(654,474),(630,500),(678,502)))+path(rect(604,334,712,352),p)+f'<circle cx="648" cy="384" r="9" fill="{k}"/><circle cx="684" cy="384" r="9" fill="{k}"/>'+rb([(648,408),(666,420),(686,408)],8,8,k)+'</g>'
        return o
elif state=='green-bay':
    BG,INK,PALE=(150,196,110),(18,56,44),(255,246,222);CHE,GRN,RED=(252,196,44),(28,92,66),(226,84,52);b,k,p,c,g,rd=map(h,(BG,INK,PALE,CHE,GRN,RED));dc,br,sk=h((226,154,24)),h((150,76,38)),h((255,214,172))
    TITLE=('威斯康辛',(54,54,826,274),PALE,18);CITY,YEAR,NO=('绿湾',(560,814,974,964),130),'2024','RUN50 20'
    PANELS=[(CHE,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=f'<circle cx="1470" cy="150" r="80" fill="{rd}"/>'
        # the stadium bowl and the field
        o+=path(P((0,470),(330,400),(1270,400),(1600,470),(1600,640),(0,640)),g)
        for j in range(3):
            y=430+j*46;o+=''.join(f'<circle cx="{x}" cy="{y+(x//41%2)*6}" r="11" fill="{[c,p,c,dc][(x//46+j)%4]}"/>' for x in range(20+j*18,1600,46) if not(y<440 and (x<230 or x>1370)))
        o+=f'<path d="M0 590 H1600 V800 H0Z" fill="{h((74,150,78))}"/>'+''.join(path(P((x,590),(x+10,590),(x+s_+12,800),(x+s_-4,800)),p) for x,s_ in((120,-120),(400,-70),(1190,70),(1470,120)))
        o+=rb([(96,640),(96,330)],14,14,c)+rb([(20,470),(172,470)],14,14,c)+rb([(24,474),(24,300)],12,12,c)+rb([(168,474),(168,300)],12,12,c)
        # a cow with the cheese hat, holding the ball
        cx=1080
        o+=path(f'M{cx-210} 800 C{cx-220} 640 {cx-130} 590 {cx} 590 C{cx+130} 590 {cx+220} 640 {cx+210} 800Z',g)+path(P((cx-60,596),(cx+60,596),(cx+34,640),(cx-34,640)),c)
        o+=path(f'M{cx-150} 420 C{cx-250} 380 {cx-290} 420 {cx-280} 470 C{cx-230} 500 {cx-180} 490 {cx-140} 470Z',k)+path(f'M{cx+150} 420 C{cx+250} 380 {cx+290} 420 {cx+280} 470 C{cx+230} 500 {cx+180} 490 {cx+140} 470Z',k)
        o+=path(f'M{cx-150} 380 C{cx-150} 300 {cx+150} 300 {cx+150} 380 C{cx+150} 470 {cx+120} 620 {cx} 620 C{cx-120} 620 {cx-150} 470 {cx-150} 380Z',p)+path(f'M{cx+30} 322 C{cx+120} 320 {cx+150} 350 {cx+150} 390 C{cx+146} 450 {cx+110} 486 {cx+70} 470 C{cx+30} 450 {cx+20} 380 {cx+30} 322Z',k)
        o+=f'<ellipse cx="{cx}" cy="562" rx="104" ry="64" fill="{h((246,160,150))}"/><circle cx="{cx-38}" cy="552" r="12" fill="{k}"/><circle cx="{cx+38}" cy="552" r="12" fill="{k}"/>'+rb([(cx-40,590),(cx,604),(cx+40,590)],8,8,k)
        o+=f'<circle cx="{cx-62}" cy="430" r="20" fill="{k}"/><circle cx="{cx-56}" cy="424" r="6" fill="{p}"/><circle cx="{cx+72}" cy="430" r="26" fill="{p}"/><circle cx="{cx+70}" cy="431" r="17" fill="{k}"/>'
        o+=path(P((cx-226,330),(cx+236,330),(cx+214,246),(cx-150,150)),c)+path(P((cx-226,330),(cx+236,330),(cx+230,356),(cx-222,356)),dc)+''.join(f'<ellipse cx="{cx+x}" cy="{y}" rx="{w}" ry="{w*.72}" fill="{dc}"/>' for x,y,w in((-96,280,26),(-14,236,18),(44,294,30),(128,270,18),(176,306,16)))
        o+=rb([(cx-176,700),(cx-120,760),(cx-40,744)],58,48,g)+f'<g transform="rotate(-18 {cx+30} 716)"><path d="M{cx-86} 716 C{cx-40} 646 {cx+100} 646 {cx+146} 716 C{cx+100} 786 {cx-40} 786 {cx-86} 716Z" fill="{br}"/>'+path(rect(cx-10,711,cx+70,719)+' '+' '.join(rect(cx+x,700,cx+x+7,730) for x in(0,18,36,54)),p)+'</g>'+rb([(cx+176,700),(cx+150,770),(cx+96,770)],58,48,g)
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
        # fire under and above the furnace
        fl=lambda x,y,z,c:path(f'M{x-50*z} {y} C{x-76*z} {y-70*z} {x-30*z} {y-96*z} {x-26*z} {y-150*z} C{x+4*z} {y-126*z} {x+12*z} {y-100*z} {x+14*z} {y-84*z} C{x+30*z} {y-96*z} {x+34*z} {y-112*z} {x+34*z} {y-122*z} C{x+74*z} {y-76*z} {x+62*z} {y-26*z} {x+48*z} {y}Z',c)
        X=930
        o+=fl(X-120,776,1.0,f)+fl(X+120,776,1.0,f)+fl(X,784,1.35,f)+fl(X,784,.78,g)+fl(X-120,776,.5,g)+fl(X+120,776,.5,g)
        o+=rb([(X-170,600),(X-206,690),(X-190,778)],56,34,bd)+rb([(X+170,600),(X+206,690),(X+190,778)],56,34,bd)
        # runner rising from the furnace, arms up
        o+=rb([(X-46,300),(X-104,220),(X-96,130)],34,26,p)+rb([(X+46,300),(X+104,220),(X+96,130)],34,26,p)+path(rect(X-64,262,X+64,420),h((248,228,186)))+''.join(rb([(X+a_,y),(X+a_+22,y-6),(X+a_+46,y+2)],8,6,c) for a_,y,c in((-56,292,h(BG)),(6,300,h((34,44,92))),(-52,326,h((34,44,92))),(10,334,h(BG))))
        o+=path(P((X-62,150),(X-70,84),(X-40,112),(X-30,60),(X-4,104),(X+14,52),(X+32,104),(X+60,70),(X+62,150)),k)+f'<rect x="{X-62}" y="118" width="124" height="130" rx="26" fill="{p}"/>'+path(rect(X-68,126,X+68,158),h((34,44,92)))+''.join(f'<circle cx="{X+v}" cy="142" r="5" fill="{p}"/>' for v in(-48,-24,0,24,48))
        o+=f'<rect x="{X-50}" y="168" width="46" height="30" rx="8" fill="{g}"/><rect x="{X+6}" y="168" width="46" height="30" rx="8" fill="{g}"/>'+path(rect(X-8,178,X+10,185),k)+rb([(X-18,218),(X,228),(X+22,216)],8,8,k)
        o+=path(f'M{X-236} 400 C{X-260} 560 {X-180} 660 {X} 660 C{X+180} 660 {X+260} 560 {X+236} 400Z',br)+path(rect(X-262,372,X+262,418),bd)+path(rect(X-232,470,X+232,486),bd)
        for q in(-1,1):o+=rb([(X+q*236,452),(X+q*310,430),(X+q*310,350),(X+q*256,340)],26,26,bd)
        o+=f'<circle cx="{X}" cy="560" r="52" fill="{k}"/>'+fl(X,598,.44,f)+fl(X,598,.24,g)
        o+=fl(X-196,376,.5,f)+fl(X+196,376,.5,f)+fl(X-196,376,.26,g)+fl(X+196,376,.26,g)
        return o
elif state=='yuanan':
    BG,INK,PALE=(126,198,238),(22,58,48),(255,246,214);YE,SILK,GREEN=(255,206,28),(240,92,40),(58,140,70);b,k,p,y_,sk,gr=map(h,(BG,INK,PALE,YE,SILK,GREEN));far,mid,am,dk=h((92,160,196)),h((44,112,116)),h((240,168,14)),h((196,62,24))
    TITLE=('湖北',(48,52,470,308),INK,20);CITY,YEAR,NO=('远安',(552,814,982,964),90),'2017','RUNCN 1'
    PANELS=[(YE,INK),(INK,YE),(SILK,PALE)];BAND,LINE=INK,PALE
    def art():
        o=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p}"/>' for x,y,r in((620,214,44),(672,188,58),(734,212,46),(180,420,34),(222,398,46),(272,420,36)))+path(rect(580,214,778,258),p)+path(rect(150,420,304,454),p)
        # the rounded hills north of the county town, one behind another
        o+=path('M0 800 V530 C60 470 120 470 170 520 C230 430 310 430 370 510 C430 440 500 430 560 500 C620 420 700 410 760 490 C830 400 920 400 980 480 C1050 410 1130 420 1190 490 C1260 420 1350 410 1410 480 C1480 430 1550 440 1600 480 V800Z',far)
        o+=path('M0 800 V580 C50 530 100 530 140 572 C190 506 260 510 300 566 C360 520 430 524 480 574 C540 520 620 520 670 570 C720 516 800 512 850 566 C910 510 990 516 1040 570 C1100 520 1170 520 1220 568 C1290 510 1370 512 1420 564 C1480 524 1550 530 1600 566 V800Z',mid)
        # flowers all the way to the front, rows running to one point
        o+=path('M0 590 C400 566 1200 566 1600 590 V800 H0Z',y_)
        for x in range(-1500,3200,150):
            if not 620<x<1330:o+=path(P((960+(x-960)*.16,592),(960+(x-960)*.16+5,592),(x+46,800),(x,800)),am)
        for x,z in((170,576),(250,578),(1340,578)):o+=path(rect(x,z-22,x+44,z+8),p)+path(P((x-8,z-20),(x+22,z-42),(x+52,z-20)),sk)
        # Leizu's silk: down from the sky over the hills, then flat as the road
        o+=path('M1600 96 C1440 60 1330 150 1230 236 C1130 322 1010 330 930 400 C850 470 872 540 940 590 L986 590 C950 540 960 490 1030 440 C1120 384 1240 372 1340 290 C1430 216 1510 190 1600 214Z',k)
        o+=path('M1600 112 C1450 78 1344 164 1244 250 C1140 338 1022 344 944 412 C872 474 890 540 952 590 L974 590 C934 540 944 482 1020 428 C1110 370 1230 358 1330 276 C1424 200 1506 172 1600 196Z',sk)
        o+=path('M1600 150 C1480 124 1390 190 1296 268 C1190 352 1070 356 984 424 C926 470 926 530 964 590 L974 590 C934 540 944 482 1020 428 C1110 370 1230 358 1330 276 C1424 200 1506 172 1600 196Z',dk)
        o+=path('M936 590 H992 C1040 640 1180 700 1370 800 H640 C800 720 900 650 936 590Z',k)+path('M948 590 H980 C1024 644 1150 710 1320 800 H690 C826 724 912 654 948 590Z',sk)
        o+=path('M962 590 H967 C970 650 1000 720 1040 800 H962 C958 720 962 650 962 590Z',p)
        # big blossoms close by
        def fl(x,y,z,a=0):return f'<g transform="translate({x} {y}) rotate({a}) scale({z})">'+''.join(f'<ellipse cx="{17*c}" cy="{17*s}" rx="17" ry="17" fill="{k}"/>' for c,s in((1,1),(1,-1),(-1,1),(-1,-1)))+''.join(f'<ellipse cx="{17*c}" cy="{17*s}" rx="13" ry="13" fill="{y_}"/>' for c,s in((1,1),(1,-1),(-1,1),(-1,-1)))+f'<circle r="7" fill="{sk}"/></g>'
        for x,top,s in((120,470,1),(330,540,.9),(1530,560,.8)):
            o+=f'<path d="M{x} 800 C{x+10} 700 {x-14} 620 {x} {top}" fill="none" stroke="{k}" stroke-width="22" stroke-linecap="round"/><path d="M{x} 800 C{x+10} 700 {x-14} 620 {x} {top}" fill="none" stroke="{gr}" stroke-width="11" stroke-linecap="round"/>'
            o+=path(f'M{x} 752 C{x+30} 690 {x+84} 676 {x+118} 690 C{x+104} 736 {x+50} 764 {x} 752Z',k)+path(f'M{x+12} 744 C{x+38} 702 {x+74} 690 {x+100} 698 C{x+86} 726 {x+46} 748 {x+12} 744Z',gr)
            o+=''.join(fl(x+u*s,top+v*s,z*s,a) for u,v,z,a in((-46,96,1,10),(44,82,1.05,-12),(-40,30,1.05,-8),(40,16,1,14),(0,-34,1.1,0),(4,56,1,30)))
        # the striped balloon that stood in the flower sea
        x,y=1350,452;o+='<g transform="translate(1350 452) scale(.86) translate(-1350 -452)">'+path(P((x-46,y+120),(x+46,y+120),(x+22,y+176),(x-22,y+176)),k)+f'<ellipse cx="{x}" cy="{y}" rx="122" ry="132" fill="{k}"/>'+path(P((x-98,y+70),(x+98,y+70),(x+34,y+150),(x-34,y+150)),k)
        o+=f'<ellipse cx="{x}" cy="{y}" rx="110" ry="120" fill="{p}"/>'+path(P((x-88,y+70),(x+88,y+70),(x+28,y+138),(x-28,y+138)),p)
        o+=f'<path d="M{x} {y-120} C{x-150} {y-110} {x-140} {y+60} {x-28} {y+138} L{x-10} {y+138} C{x-80} {y+50} {x-80} {y-90} {x} {y-120} C{x+80} {y-90} {x+80} {y+50} {x+10} {y+138} L{x+28} {y+138} C{x+140} {y+60} {x+150} {y-110} {x} {y-120}Z" fill="{gr}"/>'+f'<ellipse cx="{x}" cy="{y+8}" rx="18" ry="128" fill="{gr}"/>'
        return o+path(rect(x-26,y+172,x+26,y+206),k)+path(rect(x-17,y+180,x+17,y+198),y_)+'</g>'
elif state=='wuhan17':
    BG,INK,PALE=(34,92,200),(16,34,84),(255,248,226);YE,RED,AQ=(255,210,30),(226,64,52),(126,206,232);b,k,p,y_,rd,aq=map(h,(BG,INK,PALE,YE,RED,AQ));far,mid,dk,sky,riv=h((70,128,222)),h((40,130,118)),h((226,158,10)),h((196,230,244)),h((24,66,158))
    TITLE=('湖北',(48,52,470,308),PALE,20);CITY,YEAR,NO=('武汉',(552,814,982,964),90),'2017','RUNCN 2'
    PANELS=[(YE,INK),(INK,YE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);o='';X,T,E=1010,64,372
        # rain everywhere except under the umbrella
        for i,(x,y) in enumerate([(u,v) for v in range(40,620,74) for u in range(-40,1700,104)]):
            x+=(i*37)%61;y+=(i*23)%47
            if (x<500 and y<350) or (500<x<1530 and y>20) :continue
            o+=ln((x,y),(x-20,y+52),8,far if i%3 else aq)
        # the dry, bright air below the canopy
        o+=path(f'M{X-480} {E-40} H{X+480} L{X+540} 640 H{X-540}Z',sky)
        # Snake Hill with the Yellow Crane Tower, and the TV tower on Tortoise Hill
        o+=path('M480 640 C560 584 660 556 800 556 C930 556 1010 594 1080 640Z',mid)+path('M1120 640 C1200 582 1280 560 1350 560 C1430 560 1500 600 1550 640Z',h((30,104,106)))
        o+=path(P((1338,566),(1362,566),(1355,452),(1345,452)),k)+path(P((1312,452),(1388,452),(1374,418),(1326,418)),rd)+path(rect(1320,404,1380,418),k)+path(P((1342,404),(1358,404),(1352,344),(1348,344)),k)
        x=800
        for i,(w,y) in enumerate(((120,560),(104,516),(88,476),(70,440))):
            o+=path(rect(x-w*.66,y-32,x+w*.66,y+2),rd)+''.join(path(rect(x+u*w*.34-5,y-28,x+u*w*.34+5,y),p) for u in(-1.5,-.5,.5,1.5))
            o+=path(f'M{x-w-20} {y-44} C{x-w} {y-34} {x-w*.8} {y-38} {x-w*.56} {y-58} H{x+w*.56} C{x+w*.8} {y-38} {x+w} {y-34} {x+w+20} {y-44} C{x+w+6} {y-22} {x+w*.8} {y-24} {x+w*.7} {y-24} H{x-w*.7} C{x-w*.8} {y-24} {x-w-6} {y-22} {x-w-20} {y-44}Z',k)+path(f'M{x-w-4} {y-37} C{x-w*.9} {y-33} {x-w*.74} {y-36} {x-w*.52} {y-52} H{x+w*.52} C{x+w*.74} {y-36} {x+w*.9} {y-33} {x+w+4} {y-37} C{x+w} {y-30} {x+w*.8} {y-30} {x+w*.7} {y-30} H{x-w*.7} C{x-w*.8} {y-30} {x-w} {y-30} {x-w-4} {y-37}Z',y_)
        o+=path(P((x-34,384),(x+34,384),(x+8,364),(x-8,364)),k)
        # the shaft, in front of the hills
        o+=ln((X,E-30),(X,640),34,k)+ln((X,E-30),(X,640),17,rd)
        # the umbrella
        a0,a1=X-500,X+500;r_=[X-500,X-300,X-100,X+100,X+300,X+500]
        sc=''.join(f' Q{(r_[i]+r_[i-1])/2} {E-44} {r_[i-1]} {E}' for i in range(5,0,-1))
        o+=path(f'M{a0} {E} C{a0+30} {T+110} {X-250} {T} {X} {T} C{X+250} {T} {a1-30} {T+110} {a1} {E}{sc}Z',k)
        I=lambda q:X+(q-X)*.968;i0,i1=I(a0),I(a1);sc2=''.join(f' Q{(I(r_[i])+I(r_[i-1]))/2} {E-60} {I(r_[i-1])} {E-19}' for i in range(5,0,-1))
        o+=path(f'M{i0} {E-19} C{i0+34} {T+118} {X-244} {T+14} {X} {T+14} C{X+244} {T+14} {i1-34} {T+118} {i1} {E-19}{sc2}Z',y_)
        o+=path(f'M{X} {T+14} C{X+120} {T+40} {I(r_[4])-10} {T+150} {I(r_[4])} {E-19} Q{(I(r_[4])+I(r_[5]))/2} {E-60} {i1} {E-19} C{i1-34} {T+118} {X+244} {T+14} {X} {T+14}Z',dk)
        for q,m in((r_[1],-170),(r_[2],-62),(r_[3],62),(r_[4],170)):o+=f'<path d="M{X} {T+14} C{X+m*.8} {T+50} {I(q)+(6 if m<0 else -6)} {T+170} {I(q)} {E-19}" fill="none" stroke="{k}" stroke-width="9"/>'
        o+=path(rect(X-9,T-36,X+9,T+10),k)+f'<path d="M{X-380} {T+214} C{X-330} {T+120} {X-250} {T+70} {X-176} {T+52}" fill="none" stroke="{p}" stroke-width="16" stroke-linecap="round"/>'
        # the river and the double-deck truss bridge, a train on the lower deck
        o+=path(rect(0,640,1600,800),riv)
        for x in range(70,1600,292):o+=path(P((x-26,690),(x+26,690),(x+36,800),(x-36,800)),k)+path(P((x-17,698),(x+4,698),(x+4,800),(x-24,800)),p)
        o+=path(rect(0,612,1600,632),k)+path(rect(0,616,1600,624),p)+path(rect(0,678,1600,704),k)+path(rect(0,684,1600,694),p)
        for j in range(0,6):o+=path(rect(560+j*92,646,644+j*92,680),y_ if j else rd)+''.join(path(rect(572+j*92+u*24,652,586+j*92+u*24,664),k) for u in range(3))
        for x in range(-20,1640,73):o+=ln((x,682),(x+36.5,628),9,p)+ln((x+36.5,628),(x+73,682),9,p)
        # bridgehead towers, and the small umbrellas of the people along the road
        for x in(330,1440):
            o+=path(rect(x-44,520,x+44,704),k)+path(rect(x-34,530,x+34,696),p)+path(P((x-66,524),(x-44,490),(x+44,490),(x+66,524)),k)+path(P((x-34,490),(x,452),(x+34,490)),k)+path(P((x-50,516),(x-38,498),(x+38,498),(x+50,516)),rd)+''.join(path(rect(x+u-5,546,x+u+5,660),h(BG)) for u in(-18,0,18))
        for x,c,z in((66,rd,1),(150,y_,.84),(226,aq,1),(470,y_,1),(1556,rd,.9)):
            o+=path(rect(x-4,540,x+4,616),k)+path(f'M{x-46*z} 566 C{x-38*z} {566-52*z} {x-12*z} {566-62*z} {x} {566-64*z} C{x+12*z} {566-62*z} {x+38*z} {566-52*z} {x+46*z} 566 Q{x+31*z} {566-15*z} {x+16*z} 566 Q{x} {566-15*z} {x-16*z} 566 Q{x-31*z} {566-15*z} {x-46*z} 566Z',k)+path(f'M{x-34*z} {566-14*z} C{x-28*z} {566-42*z} {x-10*z} {566-52*z} {x} {566-54*z} C{x+10*z} {566-52*z} {x+28*z} {566-42*z} {x+34*z} {566-14*z} Q{x} {566-24*z} {x-34*z} {566-14*z}Z',c)
        for x0,x1,y in((120,270,748),(430,580,770),(700,860,736),(980,1160,768),(1230,1370,742),(1470,1590,772)):o+=ln((x0,y),(x1,y),8,far)
        return o
elif state=='changzhi17':
    BG,INK,PALE=(206,226,64),(46,32,30),(255,248,224);ORG,BRK,TEA=(250,124,26),(164,158,146),(22,112,100);b,k,p,og,bk,te=map(h,(BG,INK,PALE,ORG,BRK,TEA));yl,bd,hl,aq,a2,ry=h((255,206,54)),h((112,106,100)),h((150,176,44)),h((120,214,226)),h((70,176,200)),h((228,160,70))
    TITLE=('山西',(54,54,470,290),INK,26);CITY,YEAR,NO=('长治',(552,814,982,964),90),'2017','RUNCN 4'
    PANELS=[(ORG,INK),(INK,BG),(TEA,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);X,Y=985,330
        # the sun with its rays
        R_=lambda r,a:(X+r*math.sin(a),Y-r*math.cos(a));n=26
        o=path(P(*[R_(372 if i%2 else 288,math.pi*i/n) for i in range(2*n)]),og)+f'<circle cx="{X}" cy="{Y}" r="262" fill="{yl}"/><circle cx="{X}" cy="{Y}" r="232" fill="{p}"/>'
        # the Taihang hills and the long climb
        o+=path('M0 800 V560 C140 500 240 540 360 500 C470 462 560 520 700 500 C900 470 1180 520 1300 452 C1400 400 1500 420 1600 384 V800Z',hl)
        # the gate: brick platform with its arch, two storeys with turned-up roofs
        o+=path(P((X-268,690),(X-238,446),(X+238,446),(X+268,690)),k)+path(P((X-252,690),(X-224,462),(X+224,462),(X+252,690)),bk)
        for j in range(8):
            y=484+j*26;o+=path(rect(X-226-j*3,y,X+226+j*3,y+4),bd)+''.join(path(rect(x+(j%2)*22,y-22,x+(j%2)*22+4,y),bd) for x in range(X-206,X+190,44))
        o+=''.join(path(rect(x,426,x+30,452),k)+path(rect(x+7,433,x+23,452),bk) for x in range(X-242,X+230,50))+path(arch(X,70,560,700),k)+path(arch(X,54,562,700),h((90,40,34)))+path(rect(X-74,486,X+74,526),k)+path(rect(X-66,493,X+66,519),yl)
        for w,y in((170,426),(122,326)):
            o+=path(rect(X-w*.8,y-62,X+w*.8,y),k)+path(rect(X-w*.8+9,y-54,X+w*.8-9,y-6),h((206,52,48)))+''.join(path(rect(X+u*w*.3-8,y-62,X+u*w*.3+8,y),k) for u in(-2,-1,0,1,2))
            o+=path(f'M{X-w-46} {y-88} C{X-w-10} {y-70} {X-w*.8} {y-76} {X-w*.56} {y-112} H{X+w*.56} C{X+w*.8} {y-76} {X+w+10} {y-70} {X+w+46} {y-88} C{X+w+20} {y-46} {X+w*.8} {y-50} {X+w*.7} {y-50} H{X-w*.7} C{X-w*.8} {y-50} {X-w-20} {y-46} {X-w-46} {y-88}Z',k)
            o+=path(f'M{X-w-18} {y-71} C{X-w*.9} {y-62} {X-w*.74} {y-70} {X-w*.5} {y-103} H{X+w*.5} C{X+w*.74} {y-70} {X+w*.9} {y-62} {X+w+18} {y-71} C{X+w} {y-57} {X+w*.8} {y-58} {X+w*.7} {y-58} H{X-w*.7} C{X-w*.8} {y-58} {X-w} {y-57} {X-w-18} {y-71}Z',te)
        o+=path(rect(X-62,202,X+62,222),k)+path(P((X-10,206),(X+10,206),(X,170)),k)
        # the road that only goes up
        up=lambda x:756-x*.098
        o+=path(P((0,up(0)-22),(1600,up(1600)-22),(1600,800),(0,800)),k)+path(P((0,up(0)),(1600,up(1600)),(1600,800),(0,800)),h((120,86,70)))
        o+=''.join(path(P((x,up(x)+34),(x+84,up(x+84)+34),(x+84,up(x+84)+44),(x,up(x)+44)),yl) for x in range(30,1600,170) if up(x)+40<790)
        # the horse cart of the medal
        def horse(x,y,z,c,e):
            L=[[(-60,-8),(-76,40),(-58,82)],[(-38,-6),(-32,44),(-50,84)],[(46,-8),(78,26),(64,66)],[(32,-6),(26,40),(40,82)]]
            s=''.join(rb(q,30,22,k) for q in L)+''.join(rb(q,17,10,c) for q in L)+rb([(-78,-40),(-112,-26),(-112,20)],24,10,k)+rb([(-78,-40),(-108,-24),(-110,10)],10,5,e)
            d_='M-86 -18 C-86 -52 -50 -56 -10 -48 C20 -44 36 -54 52 -82 C62 -102 76 -112 88 -126 L96 -106 C118 -96 134 -78 142 -62 C136 -46 118 -48 100 -58 C94 -44 90 -18 74 8 C60 26 -56 30 -74 12 C-84 4 -86 -8 -86 -18Z'
            s+=f'<path d="{d_}" fill="{c}" stroke="{k}" stroke-width="13" stroke-linejoin="round"/>'+rb([(84,-112),(56,-84),(36,-54),(14,-48)],18,10,e)+f'<circle cx="104" cy="-84" r="6.5" fill="{k}"/>'
            return f'<g transform="translate({x} {y}) rotate(-5.6) scale({z})">{s}</g>'
        cx=210;cy=up(cx)-22;c_=f'<path d="M-132 -66 C-160 -142 -96 -208 -6 -206 C84 -208 136 -142 116 -66Z" fill="{ry}" stroke="{k}" stroke-width="13"/>'
        c_+=''.join(rb(q,9,9,k) for q in([(-74,-192),(-92,-130),(-84,-70)],[(-4,-204),(0,-136),(-2,-70)],[(66,-186),(86,-130),(78,-70)],[(-140,-122),(-10,-134),(122,-122)]))
        c_+=f'<rect x="-150" y="-72" width="290" height="30" rx="7" fill="{bk}" stroke="{k}" stroke-width="12"/>'+ln((136,-58),(500,-62),15,k)+f'<circle cx="-20" cy="-50" r="58" fill="{p}" stroke="{k}" stroke-width="14"/>'+''.join(ln((-20-50*math.cos(v),-50-50*math.sin(v)),(-20+50*math.cos(v),-50+50*math.sin(v)),9,k) for v in(0,math.pi/4,math.pi/2,3*math.pi/4))+f'<circle cx="-20" cy="-50" r="13" fill="{k}"/>'
        o+=f'<g transform="translate({cx} {cy}) rotate(-5.6)">{c_}</g>'+horse(576,up(576)-98,.98,h((120,62,44)),k)+horse(452,up(452)-100,1.04,p,ry)
        # an ice lolly that did not survive the heat
        lx,ly=1440,up(1440)-16
        o+=f'<path d="M{lx-130} {ly+6} C{lx-140} {ly-26} {lx-60} {ly-34} {lx} {ly-30} C{lx+70} {ly-36} {lx+140} {ly-24} {lx+126} {ly+4} C{lx+80} {ly+26} {lx-80} {ly+28} {lx-130} {ly+6}Z" fill="{aq}" stroke="{k}" stroke-width="12"/>'
        z=f'<rect x="-17" y="-120" width="34" height="126" rx="15" fill="{ry}" stroke="{k}" stroke-width="12"/><path d="M-84 -116 V-330 C-84 -430 84 -430 84 -330 V-96 C84 -70 56 -70 56 -96 C56 -120 30 -120 30 -92 V-64 C30 -40 2 -40 2 -64 V-96 C2 -116 -22 -116 -24 -96 C-26 -74 -52 -74 -54 -98 C-56 -118 -84 -96 -84 -116Z" fill="{aq}" stroke="{k}" stroke-width="14" stroke-linejoin="round"/>'
        z+=path('M77 -330 C77 -380 50 -400 22 -404 C50 -380 48 -300 48 -116 C60 -116 66 -92 77 -96Z',a2)+rb([(-52,-320),(-50,-360),(-28,-382)],20,14,p)+f'<path d="M0 -24 C-16 -4 -13 12 0 12 C13 12 16 -4 0 -24Z" transform="translate(44 -6)" fill="{aq}" stroke="{k}" stroke-width="8"/>'
        o+=f'<g transform="translate({lx} {ly-16}) rotate(5)">{z}</g>'
        for x0,x1,y in((560,670,560),(1288,1360,300),(1496,1572,250)):pass
        return o
elif state=='hefei17': # flat cut-paper shapes as in the Minnesota poster: no outlines, four colours (user 2027-01-01: the last ones were too cartoonish)
    BG,INK,PALE=(226,168,66),(28,40,48),(250,240,216);RED,FAR=(200,52,38),(206,138,46);b,k,p,rd,fr=map(h,(BG,INK,PALE,RED,FAR))
    TITLE=('安徽',(54,54,490,290),INK,26);CITY,YEAR,NO=('合肥',(552,814,982,964),90),'2017','RUNCN 3'
    PANELS=[(INK,PALE),(RED,PALE),(INK,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        SX,SY=1160,322;o=f'<circle cx="{SX}" cy="{SY}" r="258" fill="{rd}"/>'
        # the crayfish is left open in the red sun, in the colour of the sky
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
        o+=f'<g transform="translate({SX} {SY+10}) rotate(14) scale(.84)">{q}</g>'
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
    BG,INK,PALE=(70,52,148),(26,24,60),(255,240,214);MEL,SAND,GRN=(238,62,74),(246,150,50),(42,142,92);b,k,p,ml,sd,gr=map(h,(BG,INK,PALE,MEL,SAND,GRN));yl,d2,d3,lg,far=h((255,206,64)),h((214,104,40)),h((150,60,58)),h((170,220,120)),h((104,72,170))
    TITLE=('内蒙古',(54,54,652,268),(255,206,64),26);CITY,YEAR,NO=('鄂尔多斯',(452,826,1084,954),70),'2017','RUNCN 5'
    PANELS=[(SAND,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        st=lambda x,y,r:path(P(*[(x+(r if i%2==0 else r*.26)*math.sin(math.pi*i/4),y-(r if i%2==0 else r*.26)*math.cos(math.pi*i/4)) for i in range(8)]),yl)
        o=''.join(st(*q) for q in((740,120,40),(866,262,22),(700,330,20),(1500,110,34),(1548,300,20),(470,372,26),(250,352,18),(930,80,16),(1420,420,18)))
        # half a watermelon hangs where the moon should be
        m=f'<path d="M-236 0 A236 236 0 0 0 236 0Z" fill="{gr}" stroke="{k}" stroke-width="18" stroke-linejoin="round"/>'+''.join(rb([(208*math.sin(a),208*math.cos(a)),(222*math.sin(a+.04),222*math.cos(a+.04))],26,26,h((24,92,64))) for a in np.linspace(-1.35,1.35,10))
        m+=f'<path d="M-200 0 A200 200 0 0 0 200 0Z" fill="{lg}"/><path d="M-182 0 A182 182 0 0 0 182 0Z" fill="{p}"/><path d="M-168 0 A168 168 0 0 0 168 0Z" fill="{ml}"/>'+rb([(-226,0),(226,0)],18,18,k)
        m+=''.join(f'<path d="M0 -17 C11 -4 11 13 0 15 C-11 13 -11 -4 0 -17Z" transform="translate({x} {y}) rotate({-x*.35})" fill="{k}"/>' for x,y in((-112,36),(-56,40),(0,36),(56,40),(112,36),(-78,86),(-26,90),(26,90),(78,86),(0,136),(-44,130),(44,130)))
        o+=f'<g transform="translate(1196 172) rotate(-14)">{m}</g>'
        # dunes, each with its shaded side
        o+=path('M0 800 V560 C180 480 320 470 480 540 C640 610 760 560 900 500 C1060 430 1240 440 1400 520 C1480 560 1550 560 1600 540 V800Z',far)
        o+=path('M0 800 V640 C160 600 300 560 440 520 C600 560 700 640 900 640 C1100 640 1240 600 1380 560 C1460 580 1540 620 1600 630 V800Z',d2)
        o+=path('M440 520 C520 580 470 640 560 700 C640 750 700 780 760 800 H0 V640 C160 600 300 560 440 520Z',sd)+path('M1380 560 C1340 620 1420 680 1400 740 L1390 800 H820 C900 720 1100 640 1380 560Z',sd)
        # the lit yurt
        x,y=236,628
        o+=f'<path d="M{x-150} {y} V{y-96} H{x+150} V{y}Z" fill="{p}" stroke="{k}" stroke-width="15" stroke-linejoin="round"/><path d="M{x-172} {y-92} C{x-120} {y-150} {x-60} {y-182} {x-34} {y-188} H{x+34} C{x+60} {y-182} {x+120} {y-150} {x+172} {y-92}Z" fill="{p}" stroke="{k}" stroke-width="15" stroke-linejoin="round"/>'
        o+=path(rect(x-34,y-208,x+34,y-184),k)+path(rect(x-142,y-84,x+142,y-62),h((30,104,196)))+''.join(path(P((u-13,y-73),(u,y-82),(u+13,y-73),(u,y-64)),p) for u in range(x-120,x+130,40))
        o+=f'<path d="M{x-36} {y} V{y-70} H{x+36} V{y}Z" fill="{yl}" stroke="{k}" stroke-width="13"/>'+rb([(x,y),(x,y-68)],9,9,k)+''.join(rb([(x+s*26,y-184),(x+s*84,y-98)],8,8,ml) for s in(-1,1))
        # the camel train on the ridge
        def camel(cx,cy,z,c,e):
            L=[[(-52,-6),(-62,42),(-54,92)],[(-30,0),(-26,46),(-36,92)],[(48,-4),(58,42),(48,92)],[(30,0),(26,48),(34,92)]]
            s=''.join(rb(q,30,23,k) for q in L)+rb([(-72,-30),(-92,-6),(-86,20)],20,14,k)
            bd='M-76 4 C-88 -36 -72 -52 -54 -56 C-50 -98 -22 -104 -12 -62 C-4 -56 6 -56 12 -64 C18 -106 48 -100 54 -58 C70 -52 82 -46 92 -62 C104 -84 102 -110 108 -132 C114 -148 132 -150 146 -142 C160 -138 168 -126 162 -118 C150 -112 138 -116 132 -110 C130 -78 128 -36 104 -10 C84 12 60 22 0 22 C-40 22 -70 20 -76 4Z'
            s+=f'<path d="{bd}" fill="{c}" stroke="{k}" stroke-width="15" stroke-linejoin="round"/>'+''.join(rb(q,15,9,c) for q in L)+rb([(-48,-58),(-34,-84),(-20,-58)],12,12,e)+rb([(18,-60),(33,-86),(48,-56)],12,12,e)
            s+=path('M-12 -58 L12 -58 L22 2 H-22Z',ml,f'stroke="{k}" stroke-width="9" stroke-linejoin="round"')+rb([(-16,-16),(16,-16)],7,7,yl)+f'<circle cx="132" cy="-132" r="6" fill="{k}"/>'+rb([(106,-138),(100,-150)],13,8,k)
            return f'<g transform="translate({cx} {cy}) scale({z})">{s}</g>'
        o+=rb([(680,578),(736,600),(790,590)],8,8,k)+rb([(920,580),(980,602),(1030,584)],8,8,k)+rb([(1170,570),(1230,590),(1286,556)],8,8,k)
        o+=camel(606,612,.9,h((232,176,104)),d3)+camel(842,616,.94,p,d2)+camel(1088,608,.98,h((232,176,104)),d3)+camel(1346,580,1.02,p,d2)
        for q in([(60,716),(200,690),(330,716)],[(420,760),(520,736),(640,764)],[(960,760),(1080,724),(1230,736)],[(1120,784),(1220,764),(1340,776)]):o+=rb(q,5,5,d2)
        return o
elif state=='guangan':
    BG,INK,PALE=(196,36,42),(30,26,34),(255,243,220);GOLD,GREEN=(250,190,70),(60,120,92);b,k,p,g_,gr=map(h,(BG,INK,PALE,GOLD,GREEN));far,mid,dk=h((226,92,70)),h((150,24,38)),h((34,78,64))
    TITLE=('四川',(48,52,470,308),PALE,20);CITY,YEAR,NO=('广安',(552,814,982,964),90),'2017','RUNCN 7'
    PANELS=[(GOLD,INK),(INK,GOLD),(GREEN,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=f'<circle cx="1090" cy="330" r="238" fill="{g_}"/>'
        # Huaying mountains with bands of mist
        o+=path('M0 800 V520 C110 430 190 470 290 400 C390 340 450 440 560 430 C690 420 740 330 860 360 C980 392 1040 480 1160 440 C1290 400 1380 320 1600 420 V800Z',far)
        o+=path('M0 800 V600 C140 520 260 580 380 530 C520 470 640 560 780 540 C940 520 1060 600 1220 560 C1360 530 1480 560 1600 520 V800Z',mid)
        for x0,x1,y,w in((60,420,506,15),(300,620,548,11),(1180,1530,498,15),(1040,1290,540,11)):o+=ln((x0,y),(x1,y),w,p)
        # a tiled wall on which the two cats sit
        o+=path(rect(0,668,1600,800),gr)+path(rect(0,652,1600,682),k)
        for x in range(-20,1620,64):o+=path(f'M{x} 682 H{x+54} V700 A27 27 0 0 1 {x} 700Z',dk)
        def cat(x,f,e,out,flip=1):
            s=f'<g transform="translate({x} 0) scale({flip} 1)">'
            tail=f'<path d="M96 632 C190 640 214 560 176 506 C158 480 178 452 204 462" fill="none" stroke="{out}" stroke-width="44" stroke-linecap="round"/><path d="M96 632 C190 640 214 560 176 506 C158 480 178 452 204 462" fill="none" stroke="{f}" stroke-width="28" stroke-linecap="round"/>'
            body='M-104 656 C-132 560 -96 452 -62 408 H62 C96 452 132 560 104 656Z';head='M-112 236 L-96 120 L-36 172 H36 L96 120 L112 236 C140 330 84 414 0 414 C-84 414 -140 330 -112 236Z'
            for d in(body,head):s+=f'<path d="{d}" fill="{f}" stroke="{out}" stroke-width="16" stroke-linejoin="round"/>'
            s=s.replace('">','">'+tail,1)
            s+=path('M-84 164 L-76 206 L-54 190Z M84 164 L76 206 L54 190Z',h((236,120,110)))
            for q in(-1,1):s+=f'<ellipse cx="{q*48}" cy="286" rx="25" ry="29" fill="{g_}"/><ellipse cx="{q*48+5}" cy="286" rx="9" ry="23" fill="{k}"/>'+ln((q*66,344),(q*142,330),6,e)+ln((q*66,358),(q*140,366),6,e)
            s+=path('M-15 330 H15 L0 348Z',h((236,120,110)))+f'<path d="M-24 364 Q-10 376 0 358 Q10 376 24 364" fill="none" stroke="{e}" stroke-width="7" stroke-linecap="round"/>'
            s+=f'<path d="M-40 654 V560 M40 654 V560" fill="none" stroke="{out if f!=k else h((92,84,100))}" stroke-width="8" stroke-linecap="round"/>'
            return s+path('M-66 404 H66 L58 430 H-58Z',h(BG))+f'<circle cx="0" cy="436" r="19" fill="{g_}" stroke="{k}" stroke-width="7"/></g>'
        return o+cat(936,k,p,k,-1)+cat(1250,p,k,k)
elif state=='yichang':
    BG,INK,PALE=(150,212,196),(16,52,66),(255,248,228);SUN,RED,GREEN=(255,196,64),(226,72,40),(38,124,92);b,k,p,s_,rd,gr=map(h,(BG,INK,PALE,SUN,RED,GREEN));far,mid,wa,hi=h((112,184,172)),h((70,150,128)),h((22,104,126)),h((96,184,190))
    TITLE=('湖北',(48,52,470,308),INK,20);CITY,YEAR,NO=('宜昌',(552,814,982,964),90),'2017','RUNCN 8'
    PANELS=[(SUN,INK),(INK,SUN),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=f'<circle cx="760" cy="300" r="112" fill="{s_}"/>'
        o+=path('M420 640 C480 470 540 440 600 470 C660 380 730 420 790 480 C850 400 930 390 990 470 C1050 430 1110 500 1160 640Z',far)
        # the Yangtze bridge far down the gorge
        o+=path(rect(430,528,1180,542),k)+ln((640,540),(640,404),15,p)+ln((930,540),(930,404),15,p)
        for c in(640,930):
            for v in(34,68,102,136):o+=ln((c,410),(c-v,530),4,p)+ln((c,410),(c+v,530),4,p)
        o+=path(rect(0,612,1600,800),wa)+path(rect(610,540,664,640),k)+path(rect(904,540,956,640),k)
        # gorge walls
        o+=path('M0 800 V330 C70 350 120 330 180 372 C260 360 330 420 360 480 C430 500 470 570 500 660 L420 690 L330 704 L0 740Z',gr)+path('M1600 800 V70 C1540 60 1490 90 1450 140 C1390 150 1350 220 1346 290 C1290 320 1250 400 1260 470 C1200 500 1160 590 1130 660 L1240 690 L1600 740Z',gr)
        for d in('M60 420 C80 520 60 610 84 700','M170 420 C200 510 180 610 210 690','M290 470 C320 540 310 620 340 690','M1540 150 C1510 320 1550 480 1520 690','M1440 220 C1420 360 1456 520 1420 690','M1340 360 C1326 460 1350 560 1320 680'):o+=f'<path d="{d}" fill="none" stroke="{k}" stroke-width="10" stroke-linecap="round"/>'
        for x,y,r in((110,344,42),(230,384,40),(344,466,34),(1500,104,46),(1398,196,44),(1310,330,42),(1210,520,34)):o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{mid}"/><circle cx="{x+r*.8}" cy="{y+14}" r="{r*.7}" fill="{mid}"/>'
        # the painted pleasure boat of the Qingjiang river
        o+=path('M540 706 H1090 C1080 742 1050 760 1010 764 H640 C590 760 556 740 540 706Z',k)+path('M560 712 H1072 L1066 728 H568Z',s_)
        o+=path(rect(640,606,980,706),rd)
        for x in(664,732,800,868,936):o+=path(rect(x,626,x+28,706),p)
        o+=path('M592 612 C636 606 652 590 664 560 H956 C968 590 984 606 1028 612 L1016 632 H604Z',s_)+path('M592 612 H1028 L1016 632 H604Z',k)
        o+=path(rect(704,486,916,562),rd)
        for x in(728,792,858):o+=path(rect(x,502,x+34,562),p)
        o+=path('M660 490 C700 484 716 466 726 430 H894 C904 466 920 484 960 490 L948 510 H672Z',s_)+path('M660 490 H960 L948 510 H672Z',k)+path('M734 434 L810 376 L886 434Z',s_)+ln((810,392),(810,338),9,k)+path(P((812,338),(864,352),(812,368)),rd)
        for x0,x1,y in((90,300,770),(330,500,742),(1120,1300,746),(1330,1540,776),(520,600,784),(1060,1130,782)):o+=ln((x0,y),(x1,y),9,hi)
        return o
elif state=='changsha':
    BG,INK,PALE=(104,92,170),(34,28,70),(255,246,232);OR,LEAF,WAT=(255,140,36),(58,158,96),(66,116,186);b,k,p,o_,lf,wa=map(h,(BG,INK,PALE,OR,LEAF,WAT));far,mid,hi,dk=h((134,122,196)),h((78,66,142)),h((140,186,230)),h((224,100,20))
    TITLE=('湖南',(48,52,470,308),PALE,20);CITY,YEAR,NO=('长沙',(552,814,982,964),90),'2017','RUNCN 9'
    PANELS=[(OR,INK),(INK,OR),(LEAF,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=''
        for x,y,z in((690,130,1.0),(1420,120,1.15),(250,410,.8)): # rain clouds
            o+=''.join(f'<circle cx="{x+u*z}" cy="{y+v*z}" r="{r*z}" fill="{far}"/>' for u,v,r in((-70,18,46),(-14,-12,62),(56,6,52)))+path(rect(x-112*z,y+14*z,x+104*z,y+62*z),far)
        # Yuelu hill and the city
        o+=path('M0 620 C120 500 260 470 400 530 C500 570 560 600 640 620Z',mid)
        for x0,x1,y in((1260,1310,520),(1316,1372,452),(1380,1424,500),(1432,1500,420),(1508,1548,488),(1554,1600,450)):o+=path(rect(x0,y,x1,640),mid)+''.join(path(rect(x0+10,v,x0+20,v+14),h(OR))for v in range(y+18,610,46))
        o+=path(rect(0,612,1600,800),wa)
        # the bridge in the headwind
        o+=path(rect(0,574,1600,594),p)
        for x in range(60,1600,170):o+=path(rect(x,594,x+26,650),p)
        # the huge orange of Orange Isle, with its leaf
        o+=f'<circle cx="980" cy="440" r="252" fill="{k}"/><circle cx="980" cy="440" r="236" fill="{o_}"/>'+path('M980 676 C1110 676 1216 570 1216 440 C1216 380 1194 322 1156 282 C1180 440 1096 590 900 662 C926 672 952 676 980 676Z',dk)
        for x,y in((860,360),(910,440),(840,470),(960,350),(930,540),(1020,430),(1040,530),(1090,400),(880,560)):o+=f'<circle cx="{x}" cy="{y}" r="7" fill="{dk}"/>'
        o+=path('M966 214 C968 176 984 152 1010 138 L1030 156 C1010 172 1002 190 1002 216Z',k)+path('M1000 190 C1040 96 1150 84 1226 130 C1180 210 1080 236 1000 190Z',k)+path('M1018 186 C1058 116 1138 104 1200 134 C1158 194 1084 212 1018 186Z',lf)+ln((1028,184),(1176,138),7,k)
        o+=f'<path d="M812 388 C832 322 876 276 928 256" fill="none" stroke="{p}" stroke-width="18" stroke-linecap="round"/>'
        # the long island
        o+=path('M420 716 C560 640 760 622 980 622 C1220 622 1400 650 1530 716 C1400 752 1180 764 980 764 C760 764 560 752 420 716Z',lf)
        for x,y,z in((560,640,.8),(690,622,1),(1270,622,1),(1400,644,.8)):
            o+=path(rect(x-9*z,y,x+9*z,y+62*z),k)+''.join(f'<circle cx="{x+u*z}" cy="{y+v*z}" r="{r*z}" fill="{k}"/>' for u,v,r in((-32,0,40),(30,0,40),(0,-34,46)))+''.join(f'<circle cx="{x+u*z}" cy="{y+v*z}" r="{12*z}" fill="{o_}"/>' for u,v in((-38,-6),(-6,-44),(34,-8),(2,8)))
        for x0,x1,y in((60,270,690),(150,360,744),(20,150,776),(1420,1560,764),(500,640,784),(1180,1320,786)):o+=ln((x0,y),(x1,y),8,hi)
        for x,y in((560,230),(620,330),(530,420),(700,260),(1290,240),(1370,330),(1480,260),(1550,360),(1250,360),(120,480),(310,520),(520,520),(740,210),(1440,390),(200,560),(660,470)):o+=ln((x,y),(x-16,y+48),8,hi)
        return o
elif state=='hongkong':
    BG,INK,PALE=(238,72,124),(28,24,62),(255,243,226);GOLD,TEAL,RED=(255,204,70),(18,150,166),(206,30,40);b,k,p,g_,tl,rd=map(h,(BG,INK,PALE,GOLD,TEAL,RED));far,hi,dk=h((176,44,118)),h((64,196,204)),h((140,18,40))
    TITLE=('香港',(48,52,470,308),PALE,20);CITY,YEAR,NO=('街马',(552,814,982,964),90),'2025','RUNCN 26'
    PANELS=[(GOLD,INK),(INK,GOLD),(TEAL,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=f'<circle cx="1140" cy="340" r="262" fill="{g_}"/>'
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
    TITLE=('广西',(48,52,470,308),PALE,20);CITY,YEAR,NO=('桂林',(552,814,982,964),90),'2025','RUNCN 25'
    PANELS=[(GOLD,INK),(INK,GOLD),(TEAL,PALE)];BAND,LINE=INK,PALE
    def art():
        ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=f'<circle cx="690" cy="330" r="176" fill="{p}"/><circle cx="690" cy="330" r="150" fill="{g_}"/>'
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
        # rock cracks and the eye
        for q in(((1100,470),(1086,540),(1104,610)),((1190,450),(1206,530),(1186,640)),((1300,470),(1288,560),(1310,650)),((1420,460),(1436,560),(1420,640)),((1520,470),(1530,560),(1524,640))):
            o+=path(ribbon(spline(list(q)),np.linspace(9,3,len(spline(list(q))))),tl)
        o+=f'<circle cx="962" cy="462" r="15" fill="{p}"/><circle cx="960" cy="463" r="7" fill="{k}"/>'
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
    BG,INK,PALE=(54,160,112),(18,38,40),(255,246,226);RED,GOLD,DK=(212,40,46),(252,202,48),(26,100,76);b,k,p,r_,g_,dk=map(h,(BG,INK,PALE,RED,GOLD,DK));mt,wl,w2,sk=h((38,130,94)),h((70,92,96)),h((104,130,130)),h((250,214,178))
    TITLE=('湖北',(48,52,470,308),PALE,20);CITY,YEAR,NO=('襄阳',(552,814,982,964),90),'2025','RUNCN 24'
    PANELS=[(RED,PALE),(INK,GOLD),(GOLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        o=f'<circle cx="1130" cy="330" r="270" fill="{g_}"/>'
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
    TITLE=('黑龙江',(54,54,620,270),PALE,20);CITY,YEAR,NO=('哈尔滨',(440,814,1094,964),80),'2026','RUNCN 31'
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
        # him: purple shirt, teal headband, a red sausage and a mug of kvass
        X,Y=800,560;jr=h((176,130,250));tl=h((40,184,200))
        o+=rb([(X-26,Y+140),(X-30,Y+200),(X-32,Y+250)],40,36,k)+rb([(X+26,Y+140),(X+30,Y+200),(X+32,Y+250)],40,36,k)
        o+=f'<rect x="{X-66}" y="{Y-10}" width="132" height="176" rx="30" fill="{jr}"/>'
        for a,c in(((X-50,Y+20),(X-30,Y+46)),((X+52,Y+14),(X+30,Y+36)),((X-52,Y+80),(X-26,Y+70)),((X+52,Y+84),(X+28,Y+74)),((X-40,Y+150),(X-20,Y+132)),((X+44,Y+150),(X+22,Y+134))):o+=ln(a,c,8,p)
        o+=f'<rect x="{X-36}" y="{Y+88}" width="72" height="38" rx="5" fill="{r_}"/>'+path(rect(X-24,Y+100,X+24,Y+114),p)
        o+=f'<rect x="{X-64}" y="{Y-142}" width="128" height="126" rx="28" fill="{p}"/>'+path(P((X-62,Y-130),(X-76,Y-170),(X-44,Y-160),(X-40,Y-196),(X-12,Y-166),(X+6,Y-204),(X+24,Y-166),(X+52,Y-192),(X+54,Y-158),(X+78,Y-162),(X+64,Y-126)),k)+f'<rect x="{X-70}" y="{Y-134}" width="140" height="26" rx="8" fill="{tl}"/>'
        for x in(X-26,X+30):o+=f'<rect x="{x-22}" y="{Y-98}" width="44" height="31" rx="10" fill="{k}"/>'
        o+=path(rect(X-8,Y-90,X+10,Y-82),k)
        o+=rb([(X+56,Y+22),(X+132,Y+40),(X+112,Y-22)],34,28,jr)+f'<circle cx="{X+108}" cy="{Y-34}" r="20" fill="{p}"/>'
        o+=rb([(X+14,Y-44),(X+70,Y-32),(X+130,Y-38),(X+176,Y-70)],38,38,r_)+ln((X+62,Y-26),(X+74,Y-44),6,h((240,120,100)))+ln((X+132,Y-30),(X+128,Y-52),6,h((240,120,100)))+f'<ellipse cx="{X+14}" cy="{Y-45}" rx="11" ry="19" fill="{h((246,168,150))}"/>'
        o+=rb([(X-56,Y+22),(X-116,Y+70),(X-150,Y+20)],34,28,jr)
        o+=f'<rect x="{X-232}" y="{Y-70}" width="86" height="116" rx="12" fill="{br}"/><rect x="{X-238}" y="{Y-92}" width="98" height="40" rx="20" fill="{p}"/><path d="M{X-232} {Y-34} h-22 a14 14 0 0 0 -14 14 v24 a14 14 0 0 0 14 14 h22" fill="none" stroke="{br}" stroke-width="14"/><circle cx="{X-148}" cy="{Y+12}" r="20" fill="{p}"/>'
        return o
elif state=='xining':
    BG,INK,PALE=(250,194,64),(28,34,78),(255,249,234);RED,TEA,PNK=(222,46,52),(18,132,142),(240,120,160);b,k,p,r_,t_,pk=map(h,(BG,INK,PALE,RED,TEA,PNK));m1,m2,lk,sk,sh_=h((92,112,176)),h((60,76,138)),h((255,222,138)),h((206,128,62)),h((222,206,190))
    TITLE=('青海',(54,54,470,290),INK,26);CITY,YEAR,NO=('西宁',(520,814,1014,964),110),'2026','RUNCN 30'
    PANELS=[(TEA,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c);H0=520
        flip=lambda s,y,o=.55:s+f'<g transform="translate(0 {2*y}) scale(1 -1)" opacity="{o}">{s}</g>'
        o=path(rect(0,H0,1600,800),lk)
        # low sun, clouds and the mountains, all twice: the salt lake is a mirror
        s=f'<circle cx="1010" cy="430" r="120" fill="{r_}"/>'
        s+=path(P((0,430),(160,350),(300,440),(470,430),(640,450),(820,372),(980,470),(1160,380),(1330,440),(1480,360),(1600,420),(1600,H0),(0,H0)),m1)+path(P((820,372),(870,400),(826,408),(772,394)),p)+path(P((160,350),(212,380),(164,388),(112,376)),p)+path(P((1160,380),(1214,400),(1166,412),(1120,404)),p)+path(P((1480,360),(1530,386),(1480,398),(1436,384)),p)
        s+=path('M0 470 C260 430 480 500 760 470 C1040 444 1300 500 1600 462 V520 H0Z',m2)
        cl=lambda x,y,z:path(f'M{x-100*z} {y} C{x-112*z} {y-34*z} {x-66*z} {y-50*z} {x-46*z} {y-36*z} C{x-28*z} {y-80*z} {x+38*z} {y-78*z} {x+48*z} {y-38*z} C{x+84*z} {y-54*z} {x+116*z} {y-26*z} {x+100*z} {y}Z',p)
        s+=cl(690,190,1.05)+cl(1130,130,.8)+cl(1440,230,1.1)
        o+=s+f'<g transform="translate(0 {2*H0}) scale(1 -1)">'+s.replace(m1,h((178,168,208))).replace(m2,h((132,128,188))).replace(r_,h((248,142,104)))+'</g>'
        # the little pink train on its causeway
        t=path(rect(560,510,1600,524),k)
        for x in(840,990,1140,1290,1440):t+=f'<rect x="{x}" y="448" width="136" height="58" rx="10" fill="{pk}"/>'+''.join(path(rect(x+14+i*40,460,x+40+i*40,484),p) for i in range(3))+''.join(f'<circle cx="{x+c}" cy="508" r="12" fill="{k}"/>' for c in(30,106))
        t+=path(P((700,470),(780,470),(780,430),(824,430),(824,506),(700,506)),pk)+path(rect(774,420,832,434),r_)+path(P((716,470),(740,470),(746,436),(710,436)),k)+path(rect(788,442,814,464),p)+path(P((700,506),(680,506),(700,486)),k)+''.join(f'<circle cx="{c}" cy="508" r="14" fill="{k}"/>' for c in(722,760,802))
        o+=flip(t,524,.5)
        # a camel made of salt
        c=path('M196 640 L204 540 C178 520 176 486 196 470 C214 430 246 430 262 464 C276 478 292 478 304 462 C322 430 354 430 368 468 C384 486 398 480 408 458 C420 420 424 400 438 384 C456 372 486 378 494 394 L486 408 L458 412 C452 450 444 500 412 524 L398 540 L404 640 H380 L366 556 H258 L232 556 L220 640Z',p)
        c=rb([(246,540),(252,590),(250,640)],24,18,sh_)+rb([(352,540),(348,590),(352,640)],24,18,sh_)+c
        o+=flip(c,640,.5)
        # him, wide hat and red shoe covers
        X,Y=1230,470;f=rb([(X-16,Y+120),(X-20,Y+170),(X-22,Y+206)],28,24,k)+rb([(X+18,Y+120),(X+24,Y+170),(X+28,Y+206)],28,24,k)
        for q in(-22,28):f+=f'<rect x="{X+q-18}" y="{Y+176}" width="36" height="50" rx="10" fill="{r_}"/>'+f'<rect x="{X+q-18}" y="{Y+204}" width="56" height="24" rx="11" fill="{r_}"/>'
        f+=rb([(X-34,Y+30),(X-88,Y+4),(X-118,Y-46)],24,20,t_)+rb([(X+34,Y+30),(X+88,Y+4),(X+118,Y-46)],24,20,t_)+''.join(f'<circle cx="{X+q*120}" cy="{Y-54}" r="14" fill="{p}"/>' for q in(-1,1))
        f+=f'<rect x="{X-46}" y="{Y+4}" width="92" height="130" rx="22" fill="{t_}"/>'+path(rect(X-3,Y+20,X+3,Y+126),h((244,120,60)))
        f+=f'<rect x="{X-46}" y="{Y-84}" width="92" height="88" rx="20" fill="{p}"/>'+path(f'M{X-44} {Y-62} C{X-44} {Y-140} {X-14} {Y-140} {X} {Y-122} C{X+14} {Y-140} {X+44} {Y-140} {X+44} {Y-62}Z',sk)+path(rect(X-44,Y-82,X+44,Y-68),k)+f'<ellipse cx="{X}" cy="{Y-62}" rx="92" ry="15" fill="{sk}"/>'
        for x in(X-18,X+20):f+=f'<rect x="{x-16}" y="{Y-42}" width="32" height="22" rx="7" fill="{k}"/>'
        f+=path(rect(X-4,Y-36,X+6,Y-30),k)
        o+=flip(f,Y+230,.5)
        return o
elif state=='lhasa':
    BG,INK,PALE=(28,84,168),(22,26,52),(255,250,236);GLD,RED,MAR=(250,190,50),(212,48,44),(134,30,42);b,k,p,u,r_,mr=map(h,(BG,INK,PALE,GLD,RED,MAR));m1,m2,g,sh,nv=h((74,128,200)),h((52,100,120)),h((92,148,78)),h((222,226,236)),h((20,52,120))
    TITLE=('西藏',(54,54,470,290),PALE,26);CITY,YEAR,NO=('拉萨',(520,814,1014,964),110),'2026','RUNCN 29'
    PANELS=[(RED,PALE),(INK,PALE),(GLD,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c)
        # snow peaks
        o=path(P((0,470),(150,330),(300,430),(470,300),(640,470),(820,360),(1000,450),(1200,290),(1380,400),(1500,330),(1600,420),(1600,700),(0,700)),m1)+path(P((470,300),(528,358),(500,352),(470,376),(444,350),(414,346)),p)+path(P((1200,290),(1262,342),(1230,340),(1202,366),(1172,340),(1136,338)),p)+path(P((150,330),(196,362),(150,372),(112,366)),p)
        # the palace on its hill
        o+=path('M330 700 C420 560 560 500 700 470 H1260 C1380 500 1500 580 1600 690 V720 H330Z',m2)
        w=lambda x0,x1,y0,y1,s:P((x0+s,y0),(x1-s,y0),(x1,y1),(x0,y1))
        def win(xs,ys,c,z=1):return ''.join(path(rect(x-9*z,y,x+9*z,y+22*z)+' '+rect(x-13*z,y-5*z,x+13*z,y),c) for x in xs for y in ys)
        o+=path(w(560,800,330,560,14),p)+path(w(1130,1400,350,560,14),p)+path(w(760,1180,290,590,18),p)
        o+=path(rect(570,318,792,336)+' '+rect(1140,338,1390,356),mr)+path(rect(780,276,1162,294),mr)
        o+=win(range(604,780,36),(360,410,460),k)+win(range(1216,1390,36),(380,430,480),k)
        o+=path(w(846,1110,176,470,16),mr)+path(rect(852,164,1104,184),k)+win(range(888,1090,34),(208,254,300,346,392),p,.8)
        for x,z in((906,1),(980,1.25),(1054,1)):o+=path(P((x-44*z,166),(x+44*z,166),(x+26*z,166-26*z),(x-26*z,166-26*z)),u)+path(P((x-5*z,166-24*z),(x+5*z,166-24*z),(x,166-58*z)),u)
        for x in(620,740,1190,1340):o+=path(P((x-26,(318 if x<800 else 338)),(x+26,(318 if x<800 else 338)),(x+14,(300 if x<800 else 320)),(x-14,(300 if x<800 else 320))),u)
        # zigzag stairs
        for a,c in(((690,650),(980,552)),((1270,650),(980,552)),((980,560),(980,470))):o+=path(ribbon(np.array([a,c],float),np.full(2,34)),p)+path(ribbon(np.array([a,c],float),np.full(2,6)),mr)
        o+=path('M0 640 C300 612 700 640 1000 632 C1300 626 1500 640 1600 632 V800 H0Z',g)
        # prayer flags from the title to the far side
        q=spline([(506,30),(800,60),(1200,60),(1600,24)]);o+=path(ribbon(q,np.full(len(q),4)),p);n=len(q)
        for i in range(17):
            x,y=q[int((i+.5)*n/17)];o+=path(P((x-25,y+2),(x+25,y+2),(x+22,y+46),(x-27,y+42)),(nv,p,r_,g,u)[i%5])
        # the train, and somebody outside wiping a window
        o+=path(rect(0,764,1600,772),k)+''.join(path(rect(x,772,x+34,782),k) for x in range(0,1600,70))
        o+=path(P((0,650),(1120,650),(1230,676),(1262,740),(1262,752),(0,752)),h((24,92,72)))+path(rect(0,722,1256,734),u)+path(rect(0,650,1130,658),u)
        for x in range(60,1060,170):o+=f'<rect x="{x}" y="672" width="104" height="42" rx="8" fill="{p}"/><rect x="{x+6}" y="678" width="92" height="30" rx="5" fill="{b}"/>'
        o+=path(P((1130,668),(1190,680),(1216,712),(1130,712)),b)
        for x in range(90,1240,110):o+=f'<circle cx="{x}" cy="758" r="13" fill="{k}"/>'
        X,Y=330,640;jk=h((40,176,226))
        o+=rb([(X-14,716),(X-18,752),(X-20,784)],24,20,k)+rb([(X+16,716),(X+20,752),(X+22,784)],24,20,k)+f'<rect x="{X-36}" y="{Y+6}" width="72" height="84" rx="18" fill="{jk}"/>'+rb([(X+26,Y+28),(X+66,Y+34),(X+92,Y+54)],20,16,jk)+f'<rect x="{X+80}" y="{Y+40}" width="40" height="26" rx="6" fill="{u}"/>'+rb([(X-28,Y+28),(X-50,Y+56),(X-34,Y+78)],20,16,jk)
        o+=f'<rect x="{X-40}" y="{Y-66}" width="80" height="74" rx="18" fill="{p}"/>'+path(f'M{X-44} {Y-40} C{X-44} {Y-92} {X+44} {Y-92} {X+44} {Y-40}Z',k)+path(rect(X+20,Y-48,X+74,Y-38),k)
        for x in(X+2,X+30):o+=f'<rect x="{x-14}" y="{Y-32}" width="26" height="20" rx="6" fill="none" stroke="{k}" stroke-width="6"/>'
        return o
elif state=='chuxiong':
    BG,INK,PALE=(206,58,38),(44,20,30),(255,240,210);GLD,GRN,TEA=(252,190,48),(24,104,76),(40,178,160);b,k,p,u,g,tl=map(h,(BG,INK,PALE,GLD,GRN,TEA));d1,d2,or_,sl=h((160,36,34)),h((120,26,34)),h((240,120,36)),h((226,206,170))
    TITLE=('云南',(54,54,470,290),PALE,26);CITY,YEAR,NO=('楚雄',(520,814,1014,964),110),'2026','RUNCN 28'
    PANELS=[(GLD,INK),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,c:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),c)
        X,Y=1060,330
        # the ten-month sun behind the golden bird
        o=''.join(path(P(*[(X+r*np.sin(a),Y-r*np.cos(a)) for r,a in((214,t-.13),(330,t),(214,t+.13))]),or_) for t in np.arange(10)*np.pi/5+.1)
        o+=f'<circle cx="{X}" cy="{Y}" r="200" fill="{or_}"/><circle cx="{X}" cy="{Y}" r="168" fill="{d1}"/>'
        o+=f'<path d="M0 560 C260 470 480 500 700 540 C980 470 1300 470 1600 550 V800 H0Z" fill="{d1}"/><path d="M0 640 C300 590 560 600 800 630 C1100 590 1400 590 1600 620 V800 H0Z" fill="{d2}"/>'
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
        # the green and white caterpillar in a visor, on its way through town
        seg=[(104,662),(168,634),(240,622),(312,636),(380,658),(450,640)]
        for x,y in seg:
            for dx in(-16,16):o+=path(rect(x+dx-8,y+44,x+dx+8,y+84),k)+f'<ellipse cx="{x+dx+5}" cy="{y+86}" rx="17" ry="10" fill="{tl}"/>'
        for i,(x,y) in enumerate(seg):o+=f'<ellipse cx="{x}" cy="{y}" rx="52" ry="62" fill="{(p,g)[i%2]}"/>'
        hx,hy=524,580;o+=f'<circle cx="{hx}" cy="{hy}" r="74" fill="{p}"/>'+path(P((hx-62,hy-40),(hx-58,hy-104),(hx-30,hy-76),(hx-14,hy-122),(hx+8,hy-80),(hx+34,hy-114),(hx+40,hy-70),(hx+66,hy-82),(hx+62,hy-36)),k)+path(rect(hx-74,hy-48,hx+74,hy-20),tl)+f'<rect x="{hx+30}" y="{hy-46}" width="108" height="24" rx="12" fill="{tl}"/>'
        for x in(hx-8,hx+46):o+=f'<rect x="{x-24}" y="{hy-10}" width="46" height="36" rx="10" fill="{k}"/><rect x="{x-16}" y="{hy-3}" width="30" height="22" rx="6" fill="{p}"/><circle cx="{x+4}" cy="{hy+8}" r="6" fill="{k}"/>'
        o+=rb([(hx+2,hy+42),(hx+22,hy+52),(hx+44,hy+40)],8,8,k)
        # paper lanterns of the old town
        for x,y,z in((560,110,1),(690,190,.8),(1420,120,1),(1510,250,.8)):o+=path(rect(x-2,17,x+2,y-34*z),sl)+f'<ellipse cx="{x}" cy="{y}" rx="{44*z}" ry="{36*z}" fill="{u}"/>'+path(rect(x-20*z,y-42*z,x+20*z,y-32*z)+' '+rect(x-20*z,y+32*z,x+20*z,y+42*z),k)+''.join(path(rect(x+v*z-2,y+42*z,x+v*z+2,y+70*z),p) for v in(-9,0,9))
        return o
elif state=='liupanshui':
    BG,INK,PALE=(20,104,112),(12,40,52),(236,246,240);FIR,GLD,GRN=(240,92,36),(252,196,60),(120,176,72);b,k,p,f,u,g=map(h,(BG,INK,PALE,FIR,GLD,GRN));m1,m2,m3,br=h((74,150,152)),h((38,126,124)),h((24,84,84)),h((170,92,40))
    TITLE=('贵州',(54,54,470,290),PALE,26);CITY,YEAR,NO=('六盘水',(480,814,1054,964),70),'2026','RUNCN 27'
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
        # one brown horse grazing on the grassland
        X,Y=470,640
        o+=rb([(X-88,Y-6),(X-124,Y+30),(X-116,Y+84)],26,10,u)+path(f'M{X-92} {Y-26} C{X-60} {Y-48} {X+40} {Y-42} {X+70} {Y-34} C{X+104} {Y-36} {X+134} {Y+10} {X+160} {Y+50} L{X+196} {Y+92} C{X+200} {Y+112} {X+176} {Y+118} {X+160} {Y+106} L{X+118} {Y+66} C{X+104} {Y+52} {X+92} {Y+40} {X+74} {Y+38} C{X+20} {Y+54} {X-50} {Y+52} {X-86} {Y+34} C{X-104} {Y+14} {X-104} {Y-10} {X-92} {Y-26}Z',br)
        o+=''.join(rb([(X+a_,Y+24),(X+b_,Y+72),(X+c_,Y+124)],24,13,br)+path(rect(X+c_-9,Y+116,X+c_+9,Y+128),k) for a_,b_,c_ in((-76,-88,-78),(-52,-46,-54),(48,42,46),(68,82,76)))
        o+=rb([(X+68,Y-36),(X+112,Y-16),(X+150,Y+40)],22,16,u)+path(P((X+146,Y+44),(X+150,Y+20),(X+164,Y+46)),br)+f'<circle cx="{X+166}" cy="{Y+70}" r="5" fill="{k}"/>'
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
        # headstones
        for x,y,z in((560,690,1),(640,672,.85),(716,696,1.05)):o+=path(f'M{x-28*z} {y+44*z} V{y-20*z} C{x-28*z} {y-56*z} {x+28*z} {y-56*z} {x+28*z} {y-20*z} V{y+44*z}Z',st)+path(rect(x-14*z,y-16*z,x+14*z,y-9*z)+' '+rect(x-14*z,y,x+14*z,y+7*z),h((110,122,132)))
        # road
        o+=path(P((820,800),(1560,800),(1250,600),(1130,600)),h((70,76,90)))+''.join(path(P((1190-w,y),(1190+w,y),(1190+w*1.3,y+hh),(1190-w*1.3,y+hh)),g) for y,w,hh in((620,3,22),(662,5,32),(720,8,50)))
        # the man in the red cape, fist up
        X=1190
        o+=path(f'M{X-60} 372 C{X-150} 430 {X-250} 560 {X-330} 600 C{X-240} 620 {X-200} 660 {X-170} 706 C{X-90} 680 {X+20} 690 {X+84} 660 L{X+62} 372Z',rd)
        o+=rb([(X-28,560),(X-44,650),(X-50,742)],56,44,bl)+rb([(X+28,560),(X+52,650),(X+60,742)],56,44,bl)+rb([(X-46,664),(X-52,748)],52,48,rd)+rb([(X+56,664),(X+62,748)],52,48,rd)+path(rect(X-82,736,X-26,764)+' '+rect(X+36,736,X+94,764),rd)
        o+=rb([(X+56,392),(X+112,310),(X+104,190)],56,42,bl)+f'<circle cx="{X+104}" cy="160" r="38" fill="{p}"/>'+path(rect(X+74,152,X+128,159)+' '+rect(X+74,166,X+128,173),h((222,190,150)))
        o+=path(f'M{X-78} 366 H{X+78} L{X+56} 580 H{X-56}Z',bl)+rb([(X-62,392),(X-120,460),(X-62,520)],54,40,bl)+f'<circle cx="{X-58}" cy="522" r="26" fill="{p}"/>'+path(rect(X-60,548,X+60,574),g)+path(P((X-58,572),(X+58,572),(X+34,612),(X-34,612)),rd)
        o+=path(P((X-36,404),(X+36,404),(X+48,428),(X,486),(X-48,428)),g)+path(P((X-26,416),(X+26,416),(X+32,430),(X,468),(X-32,430)),rd)
        o+=path(rect(X-22,338,X+22,376),p)+f'<rect x="{X-58}" y="216" width="116" height="136" rx="44" fill="{p}"/>'+path(f'M{X-62} 276 C{X-74} 190 {X-10} 176 {X+20} 190 C{X+66} 190 {X+70} 240 {X+60} 276 C{X+44} 250 {X+10} 240 {X-20} 250 C{X-40} 250 {X-56} 260 {X-62} 276Z',k)
        o+=path(f'M{X-58} 300 C{X-40} 314 {X+40} 314 {X+58} 300 C{X+62} 372 {X+20} 384 {X} 384 C{X-20} 384 {X-62} 372 {X-58} 300Z',h((126,112,104)))+rb([(X-22,330),(X,342),(X+24,328)],11,11,p)+f'<circle cx="{X-22}" cy="284" r="8" fill="{k}"/><circle cx="{X+24}" cy="284" r="8" fill="{k}"/>'
        # falling leaves
        for x,y,z,c in((560,330,15,og),(950,150,16,g),(1420,120,18,og),(1500,240,14,rd),(980,300,13,rd),(1380,330,14,g),(90,330,15,rd),(180,290,12,g)):o+=path(P(*[(x+(z if e%2==0 else z*.5)*np.cos(e*np.pi/5+x),y+(z if e%2==0 else z*.5)*np.sin(e*np.pi/5+x)) for e in range(10)]),c)
        return o
elif state=='baton-rouge':
    BG,INK,PALE=(96,64,154),(34,20,62),(255,246,220);GLD,ORG,LIM=(250,190,52),(240,126,36),(168,212,40);b,k,p,g,og,lm=map(h,(BG,INK,PALE,GLD,ORG,LIM));dk,wt,ms,bl=h((62,38,112)),h((58,120,132)),h((122,160,92)),h((44,120,216))
    TITLE=('路易斯安那',(54,54,870,236),GLD,8);CITY,YEAR,NO=('巴吞鲁日',(482,814,1052,964),44),'2025','RUN50 23'
    PANELS=[(GLD,INK),(INK,PALE),(LIM,INK)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=f'<circle cx="690" cy="500" r="150" fill="{og}"/>'+path('M0 560 C160 520 300 540 460 520 C640 540 820 510 1000 530 C1200 510 1400 540 1600 520 V640 H0Z',dk)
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
        # the tiger with the can
        X=1210
        o+=rb([(X+70,690),(X+150,600),(X+214,480),(X+206,330)],96,62,og)+''.join(path(P((X+a,c),(X+a+44,c+10),(X+a+2,c+22)),k) for a,c in((180,430),(176,380)))
        o+=path(f'M{X-178} 800 C{X-190} 640 {X-140} 540 {X} 540 C{X+140} 540 {X+190} 640 {X+178} 800Z',g)+f'<ellipse cx="{X-164}" cy="706" rx="42" ry="112" fill="{og}" transform="rotate(12 {X-164} 706)"/>'+''.join(path(P((X-196-i*8,660+i*38),(X-158-i*8,672+i*38),(X-198-i*8,684+i*38)),k) for i in(0,1,2))
        o+=path(rect(X-64,622,X-40,742)+' '+rect(X-64,720,X+4,742)+' '+P((X+14,742),(X+40,622),(X+62,622),(X+88,742),(X+66,742),(X+60,714),(X+42,714),(X+36,742)),h(BG))
        for q in(-1,1):o+=f'<circle cx="{X+q*116}" cy="252" r="52" fill="{og}"/><circle cx="{X+q*116}" cy="256" r="28" fill="{p}"/>'
        o+=path(f'M{X-168} 390 C{X-176} 250 {X-90} 214 {X} 214 C{X+90} 214 {X+176} 250 {X+168} 390 C{X+168} 500 {X+96} 568 {X} 568 C{X-96} 568 {X-168} 500 {X-168} 390Z',og)
        o+=f'<ellipse cx="{X-46}" cy="476" rx="72" ry="60" fill="{p}"/><ellipse cx="{X+46}" cy="476" rx="72" ry="60" fill="{p}"/>'+path(P((X-30,424),(X+30,424),(X,458)),k)+path(f'M{X-52} 496 C{X-30} 520 {X+30} 520 {X+52} 496 C{X+44} 560 {X-44} 560 {X-52} 496Z',h((196,52,60)))+rb([(X,456),(X,480)],7,7,k)
        for q in(-1,1):
            o+=f'<ellipse cx="{X+q*66}" cy="362" rx="34" ry="38" fill="{p}"/><circle cx="{X+q*58}" cy="368" r="17" fill="{k}"/><circle cx="{X+q*58+5}" cy="361" r="5" fill="{p}"/>'
            o+=''.join(path(P((X+q*x0,y0),(X+q*x0,y0+24),(X+q*x1,y1)),k) for x0,y0,x1,y1 in((168,366,112,386),(166,416,118,424),(150,466,114,458)))
        o+=path(P((X-12,214),(X+12,214),(X,290)),k)+path(P((X-62,222),(X-38,216),(X-36,276)),k)+path(P((X+62,222),(X+38,216),(X+36,276)),k)
        C_=X+206
        o+=f'<g transform="rotate(10 {C_} 210)">'+path(f'M{C_-50} 130 L{C_-38} 112 H{C_+38} L{C_+50} 130 V286 L{C_+38} 302 H{C_-38} L{C_-50} 286Z',bl)+path(rect(C_-40,108,C_+40,122),p)+path(rect(C_-50,168,C_+50,246),p)+path(P(*[(C_+(30 if e%2==0 else 13)*np.sin(e*np.pi/5),208-(30 if e%2==0 else 13)*np.cos(e*np.pi/5)) for e in range(10)]),og)+'</g>'
        o+=f'<rect x="{C_-66}" y="262" width="118" height="70" rx="32" fill="{og}"/>'+''.join(path(rect(C_-38+i*28,262,C_-33+i*28,296),k) for i in range(3))
        for x,y,z in((C_-74,96,12),(C_-10,70,16),(C_+60,88,11)):o+=f'<circle cx="{x}" cy="{y}" r="{z}" fill="{p}"/>'
        return o
elif state=='roanoke':
    BG,INK,PALE=(250,178,92),(22,34,78),(255,248,228);B1,B2,B3,B4=(146,178,214),(92,138,196),(52,98,166),(32,66,124);RED,YLW=(228,72,58),(255,214,64);b,k,p,rd,y_=map(h,(BG,INK,PALE,RED,YLW));br,dbr=h((178,112,76)),h((132,78,56))
    TITLE=('弗吉尼亚',(54,54,750,250),INK,16);CITY,YEAR,NO=('罗阿诺克',(482,814,1052,964),44),'2025','RUN50 24'
    PANELS=[(B3,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # ridge behind ridge, bluer as they come nearer
        o=path('M0 420 C120 360 220 400 330 370 C470 330 560 390 700 380 C860 350 960 300 1120 340 C1290 310 1440 350 1600 310 V800 H0Z',h(B1))
        o+=path('M0 500 C140 440 260 480 400 450 C520 420 620 440 760 470 C920 420 1080 400 1240 430 C1400 400 1500 420 1600 400 V800 H0Z',h(B2))
        o+=path('M0 590 C160 540 260 560 380 520 C480 510 560 500 660 500 C760 500 820 520 920 540 C1100 500 1260 520 1600 480 V800 H0Z',h(B3))
        # the star on its scaffold
        X,Y=664,394;S=lambda R_,t=0:[(X+(R_ if e%2==0 else R_*.42)*np.sin(e*np.pi/5),Y-(R_ if e%2==0 else R_*.42)*np.cos(e*np.pi/5)) for e in range(10)]
        for v in range(16):
            a=v*np.pi/8+.2;q=146+14*(v%2)
            if not(Y-math.cos(a)*(q+34)<272 and X+math.sin(a)*(q+34)<790) and math.cos(a)>-.6:o+=ln((X+math.sin(a)*q,Y-math.cos(a)*q),(X+math.sin(a)*(q+30),Y-math.cos(a)*(q+30)),9,y_)
        for x in(-96,-48,0,48,96):o+=ln((X+x*.84,Y-10),(X+x*.84,536),7,k)
        for q in(430,470,510):o+=ln((X-84,q),(X+84,q),6,k)
        return o+ROAD(o,rb,ln,X,Y,S,p,k,y_,rd,br,dbr,B4)
    def ROAD(_,rb,ln,X,Y,S,p,k,y_,rd,br,dbr,B4):
        o=''.join(path(P(*S(R_)),c) for R_,c in((126,k),(112,p),(90,rd),(70,p),(49,y_)))
        o+=path('M0 700 C240 640 480 690 700 660 C900 640 1060 560 1260 600 C1400 620 1500 600 1600 570 V800 H0Z',h(B4))
        # road winding up to the star
        o+=rb([(420,800),(300,742),(470,690),(620,668),(560,622),(620,584),(662,540)],92,12,h((226,216,206)))+''.join(ln(a,c,w,h((250,178,92))) for a,c,w in(((392,778),(352,760),8),((372,720),(414,706),7),((500,688),(540,680),6)))
        for x,y,z in((60,720,1.2),(150,690,.9),(230,742,1.1),(760,700,1),(840,664,.8),(900,712,1.1),(1530,640,1.1),(1460,668,.9)):
            o+=path(rect(x-5*z,y,x+5*z,y+40*z),dbr)+''.join(path(P((x-(38-j*8)*z,y+8-j*26*z),(x+(38-j*8)*z,y+8-j*26*z),(x,y-46*z-j*26*z)),h((40,112,92)) if (int(x)//10)%2 else h((58,138,96))) for j in range(3))
        # the mascot: a mountain goat in a flowered shirt and yellow sunglasses, climbing
        G=f'<g transform="rotate(-9 1180 560)">'
        for q,f in(((1030,560),dbr),((1290,560),dbr)):x,y=q;G+=rb([(x+34,y),(x+50,y+84),(x+36,y+170)],50,30,f)+path(rect(x+14,y+160,x+62,y+186),k)
        G+=path('M960 420 C940 380 900 380 890 350 C930 346 980 370 1000 400Z',br)
        for q,f in(((1030,560),br),((1290,560),br)):x,y=q;G+=rb([(x-20,y),(x-44,y+84),(x-34,y+182)],56,32,f)+path(rect(x-62,y+170,x-10,y+198),k)
        G+=path('M960 440 C970 390 1060 380 1150 388 C1240 380 1300 360 1350 350 L1410 470 C1390 560 1330 610 1240 606 C1130 616 1030 620 980 580 C950 540 950 490 960 440Z',p)
        for x,y,z,c in((1020,450,26,rd),(1120,440,22,y_),(1210,470,28,rd),(1060,540,24,y_),(1160,548,26,h((244,120,160))),(1270,540,22,y_),(1310,440,24,h((244,120,160)))):
            G+=''.join(f'<ellipse cx="{x+z*.8*math.cos(t):.0f}" cy="{y+z*.8*math.sin(t):.0f}" rx="{z*.52:.0f}" ry="{z*.52:.0f}" fill="{c}"/>' for t in [v*math.pi*2/5 for v in range(5)])+f'<circle cx="{x}" cy="{y}" r="{z*.36:.0f}" fill="{k}"/>'
        for x,y,t in((1080,490,30),(1170,500,-20),(1240,410,20),(1000,510,60),(1330,500,-30)):G+=f'<ellipse cx="{x}" cy="{y}" rx="20" ry="8" fill="{h((40,150,110))}" transform="rotate({t} {x} {y})"/>'
        G+=path('M1310 380 C1330 320 1340 270 1350 230 L1450 250 C1450 330 1440 420 1410 480 C1370 470 1330 430 1310 380Z',br)
        G+=rb([(1376,200),(1350,130),(1290,110),(1262,150)],34,10,h((236,212,160)))+rb([(1410,196),(1396,116),(1340,76),(1300,96)],34,10,h((250,230,184)))
        G+=path('M1346 250 C1310 250 1280 262 1268 284 C1300 300 1340 296 1362 280Z',dbr)
        G+=path('M1340 210 C1350 170 1430 160 1462 196 C1500 230 1540 250 1552 284 C1556 316 1530 330 1490 326 C1440 330 1390 330 1360 300 C1340 276 1334 240 1340 210Z',br)+path('M1516 262 C1546 262 1560 280 1554 302 C1540 300 1524 290 1516 262Z',k)+rb([(1498,304),(1478,317),(1454,308)],6,6,k)+path('M1440 326 L1482 328 C1480 360 1470 384 1452 400 C1440 380 1436 350 1440 326Z',p)
        G+=path('M1376 214 L1500 222 L1494 262 C1480 276 1456 272 1448 250 L1438 248 C1430 272 1396 272 1386 252Z',y_)+path('M1392 226 L1432 228 L1426 250 C1416 262 1402 258 1396 248Z',k)+path('M1452 230 L1490 233 L1484 254 C1476 264 1462 260 1458 248Z',k)+ln((1378,220),(1340,226),10,y_)
        return o+G+'</g>'
elif state=='fargo':
    BG,INK,PALE=(247,170,176),(46,30,66),(255,246,226);SIGN,CORN,CORN2,HUSK,HUSK2,RED=(20,138,166),(255,208,62),(238,172,34),(74,158,84),(40,116,72),(214,54,62);b,k,p,sg,c1,c2,g1,g2,rd=map(h,(BG,INK,PALE,SIGN,CORN,CORN2,HUSK,HUSK2,RED))
    TITLE=('北达科他',(54,54,750,250),INK,16);CITY,YEAR,NO=('法戈',(590,814,944,964),44),'2025','RUN50 25'
    PANELS=[(SIGN,PALE),(INK,PALE),(RED,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # small red sun of the hazy morning over very flat land
        o=f'<circle cx="596" cy="440" r="62" fill="{rd}"/>'+path(rect(0,560,1600,600),h((226,128,150)))+path('M0 590 C400 578 1100 584 1600 590 V800 H0Z',h((122,150,84)))
        for j,(x0,x1) in enumerate(((-900,-260),(-420,40),(60,300),(480,520),(760,960),(1180,1560),(1640,2300))):o+=path(P((560+(x0-560)*.16,596),(560+(x1-560)*.16,596),(x1,800),(x0,800)),h((88,122,70)))
        # wind turbines
        for x,y,z,t in((150,372,.9,36),(330,420,.72,48),(456,470,.5,85)):
            o+=path(P((x-5*z,y),(x+5*z,y),(x+10*z,594),(x-10*z,594)),p)
            for v in(0,120,240):
                a=math.radians(t+v);u=(math.sin(a),-math.cos(a));n=(-u[1],u[0]);o+=path(P((x+n[0]*4*z,y+n[1]*4*z),(x+u[0]*34*z+n[0]*13*z,y+u[1]*34*z+n[1]*13*z),(x+u[0]*132*z,y+u[1]*132*z),(x-n[0]*4*z,y-n[1]*4*z)),p)
            o+=f'<circle cx="{x}" cy="{y}" r="{11*z:.0f}" fill="{k}"/>'
        # the old theatre sign
        o+=path(rect(770,520,1010,690),h((150,70,62)))+''.join(path(rect(x,560,x+36,690),k) for x in(796,872,948))
        o+=path(P((838,140),(890,76),(942,140),(942,520),(838,520)),k)+path(P((850,146),(890,98),(930,146),(930,510),(850,510)),sg)
        for (i,q) in enumerate(([[(0,0),(0,52)],[(0,0),(32,0)],[(0,25),(26,25)]],[[(0,52),(16,0)],[(16,0),(32,52)],[(7,34),(25,34)]],[[(0,0),(0,52)],[(0,0),(28,4)],[(28,4),(28,24)],[(28,24),(0,28)],[(10,28),(32,52)]],[[(32,4),(0,4)],[(0,4),(0,50)],[(0,50),(32,50)],[(32,50),(32,28)],[(32,28),(18,28)]],[[(0,2),(32,2)],[(32,2),(32,50)],[(32,50),(0,50)],[(0,50),(0,2)]])):
            for a,c in q:o+=ln((874+a[0],160+i*69+a[1]),(874+c[0],160+i*69+c[1]),11,p)
        o+=path(P((742,500),(1038,500),(1060,580),(720,580)),k)+path(P((754,512),(1026,512),(1042,568),(738,568)),p)+''.join(path(rect(x,530,x+w,549),rd) for x,w in((776,64),(856,40),(912,76),(1004,10)))
        o+=''.join(f'<circle cx="{x}" cy="590" r="7" fill="{c1}"/>' for x in range(744,1050,30))
        # the college mascot: a huge cross-looking ear of corn
        o+=rb([(1380,500),(1476,520),(1508,420),(1490,330)],58,40,c1)+''.join(rb([(1492,338),(1492+a,338-c)],26,20,c1) for a,c in((-44,52),(-10,76),(28,66),(56,28)))
        o+=rb([(1120,520),(1062,600),(1080,690)],56,40,c1)
        o+=path('M1092 330 C1092 160 1160 84 1256 84 C1352 84 1420 160 1420 330 V800 H1092Z',c2)
        for i in range(10):
            y=118+i*50;w=164*min(1,(max(0,1-max(0,(330-y)/252)**2))**.5)
            for j in range(6):
                m=w/3-4;x=1256-w+j*w/3
                if m>14:o+=path(f'M{x+10:.0f} {y} H{x+m-10:.0f} Q{x+m:.0f} {y} {x+m:.0f} {y+10} V{y+34} Q{x+m:.0f} {y+44} {x+m-10:.0f} {y+44} H{x+10:.0f} Q{x:.0f} {y+44} {x:.0f} {y+34} V{y+10} Q{x:.0f} {y} {x+10:.0f} {y}Z',c1)
        o+=''.join(rb([(1256+a*.3,96),(1256+a,60),(1256+a*1.7,44+abs(a)*.5)],15,5,h((206,128,52))) for a in(-44,-20,6,30,52))
        o+=path('M1092 560 C1040 640 1060 740 1090 800 H1262 C1240 700 1180 600 1092 560Z',g1)+path('M1420 560 C1472 640 1452 740 1422 800 H1246 C1268 700 1330 600 1420 560Z',g2)+path('M1256 600 C1212 680 1206 750 1214 800 H1300 C1308 750 1300 680 1256 600Z',h((112,186,96)))
        for x in(1188,1324):o+=f'<ellipse cx="{x}" cy="292" rx="50" ry="58" fill="{k}"/><ellipse cx="{x}" cy="292" rx="40" ry="48" fill="{p}"/><circle cx="{x+(8 if x<1256 else -8)}" cy="302" r="23" fill="{sg}"/><circle cx="{x+(8 if x<1256 else -8)}" cy="302" r="11" fill="{k}"/>'
        o+=rb([(1124,206),(1180,222),(1236,256)],26,20,k)+rb([(1388,206),(1332,222),(1276,256)],26,20,k)
        o+=path('M1160 470 C1170 400 1342 400 1352 470 C1342 486 1170 486 1160 470Z',k)+path('M1176 462 C1190 416 1322 416 1336 462 C1322 472 1190 472 1176 462Z',p)+ln((1172,444),(1340,444),6,k)+''.join(ln((x,420),(x,472),6,k) for x in(1216,1256,1296))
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
        # the little farmhouse on its way to Oz
        q=path(rect(-62,-34,62,56),p)+path(P((-82,-30),(0,-98),(82,-30)),rd)+path(rect(34,-96,54,-52),k)+path(rect(-12,2,16,56),k)+path(rect(-48,-14,-24,12),k)+path(rect(28,-14,52,12),k)+path(rect(-37,-14,-34,12),p)+path(rect(39,-14,42,12),p)
        o+=f'<g transform="translate(742 424) rotate(-17)">{q}</g>'
        o+=''.join(path(P((x,y),(x+a,y+c),(x+a+6,y+c+10),(x+4,y+11)),k) for x,y,a,c in((842,478,34,-10),(690,522,28,8),(800,336,26,-14)))
        # red shoes that came off on the way
        for x,y,t in((1146,404,-16),(1178,506,20)):o+=f'<g transform="translate({x} {y}) rotate({t})">'+path('M-40 -26 C-30 -30 -22 -24 -16 -12 C-8 0 4 -2 14 -6 C28 -8 42 2 44 14 L10 14 C-4 14 -12 6 -22 2 L-27 26 H-37 L-38 0 Z',rd)+path('M6 -6 L-6 -16 L-6 2 Z M6 -6 L18 -16 L18 2 Z',p)+'</g>'
        # state flower in front
        o+='<g transform="translate(-22 0)">'+rb([(1408,800),(1396,640),(1410,420)],26,20,gn)+path('M1400 700 C1330 610 1250 620 1214 668 C1270 730 1340 740 1400 700Z',gn)+path('M1408 660 C1460 570 1540 566 1586 606 C1550 680 1470 700 1408 660Z',h((66,152,92)))
        for n,R,f,tt in((18,188,g2,10),(18,172,g1,0)):
            for i in range(n):
                o+=f'<ellipse cx="1410" cy="{346-R*.62:.0f}" rx="27" ry="{R*.40:.0f}" fill="{f}" transform="rotate({tt+i*360/n:.1f} 1410 346)"/>'
        o+=f'<circle cx="1410" cy="346" r="92" fill="{k}"/>'
        for i in range(64):
            a=i*2.39996;R=10*i**.5;o+=f'<circle cx="{1410+R*math.cos(a):.0f}" cy="{346+R*math.sin(a):.0f}" r="4.2" fill="{g2}"/>'
        o+='</g>'
        # the turtle heading for the ditch
        o+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="11" fill="{gn}"/>' for x,y in((168,716),(252,716)))+path('M120 690 C92 664 72 672 70 690 C70 706 100 712 130 708Z',gn)+path('M116 708 C124 636 288 636 298 708Z',k)+path('M132 700 C142 652 272 652 282 700Z',h((66,152,92)))+ln((180,662),(168,702),6,k)+ln((236,662),(248,702),6,k)+f'<circle cx="86" cy="684" r="4" fill="{k}"/>'
        return o
elif state=='mad-river':
    BG,INK,PALE=(204,218,96),(24,52,44),(255,248,224);RED,RED2,GOLD,PINE,MID,SKYC=(208,48,44),(150,30,38),(248,178,44),(28,104,66),(74,150,76),(62,160,190);b,k,p,rd,r2,gd,pn,md,sk=map(h,(BG,INK,PALE,RED,RED2,GOLD,PINE,MID,SKYC))
    TITLE=('佛蒙特',(54,54,690,300),INK,16);CITY,YEAR,NO=('疯河谷',(556,814,978,964),60),'2025','RUN50 27'
    PANELS=[(RED,PALE),(INK,PALE),(PINE,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f)
        # the mile-20 watermelon comes up behind the mountains instead of the sun
        o=f'<circle cx="890" cy="392" r="186" fill="{pn}"/><circle cx="890" cy="392" r="168" fill="{p}"/><circle cx="890" cy="392" r="154" fill="{rd}"/>'
        for x,y,t in((820,290,-20),(884,268,0),(950,290,20),(790,352,-28),(856,344,-8),(924,344,10),(988,352,28)):o+=f'<ellipse cx="{x}" cy="{y}" rx="7" ry="13" fill="{k}" transform="rotate({t} {x} {y})"/>'
        # green mountains, one behind the other
        o+=path('M0 430 C90 360 190 350 280 410 C380 340 500 330 620 430 C720 380 800 400 900 440 C1010 360 1140 350 1260 420 C1380 350 1500 370 1600 420 V800 H0Z',h((140,182,92)))
        o+=path('M0 520 C140 440 260 470 380 510 C520 440 680 460 820 530 C980 460 1180 470 1600 510 V800 H0Z',md)
        o+=path('M0 600 C240 560 520 590 800 600 C1100 590 1360 580 1600 600 V800 H0Z',pn)
        # river under the covered bridge
        o+=path('M330 640 C420 650 500 650 560 640 C600 700 700 740 860 800 H190 C250 750 310 700 330 640Z',sk)+''.join(rb([(x,y),(x+44,y-7),(x+92,y)],4,4,p) for x,y in((330,742),(440,712),(520,764),(390,782),(650,782)))
        # red covered bridge, the mouth open towards us
        o+=path(P((196,652),(700,652),(700,676),(196,676)),h((120,112,104)))+path(P((196,676),(262,676),(250,742),(196,742)),h((120,112,104)))+path(P((634,676),(700,676),(700,742),(646,742)),h((120,112,104)))
        o+=path(P((380,452),(690,470),(690,656),(380,656)),rd)+''.join(path(rect(x,486,x+5,652),r2) for x in range(420,690,34))+path(P((440,520),(672,528),(672,560),(440,556)),k)+''.join(ln((x,520),(x+30,560),6,rd) for x in(470,530,590,640))
        o+=path(P((296,372),(640,404),(716,478),(404,466)),h((70,84,92)))
        o+=path(P((206,470),(296,388),(390,470),(390,656),(206,656)),rd)+path('M240 656 V560 C240 500 356 500 356 560 V656Z',k)+path('M262 656 V572 C262 530 334 530 334 572 V656Z',h((120,80,54)))+path(P((282,656),(286,596),(310,596),(314,656)),h((232,214,160)))
        o+=ln((192,480),(298,382),18,p)+ln((296,382),(404,480),18,p)+path(rect(274,436,320,466),p)+path(rect(281,442,294,460),k)+path(rect(300,442,313,460),k)
        for x,y,z in((90,640,1.2),(150,668,.8),(764,640,.9),(40,690,.9)):o+=''.join(path(P((x-a*z,y-c*z),(x,y-(c+62)*z),(x+a*z,y-c*z)),h((18,72,50)) ) for a,c in((40,0),(32,34),(24,68)))+path(rect(x-5*z,y-2,x+5*z,y+18*z),k)
        # the rooster of the medal, tall as a silo
        o+=''.join(rb(q,w,10,f) for q,w,f in(([(1370,520),(1480,420),(1560,300),(1530,190)],70,h((24,80,104))),([(1380,540),(1500,480),(1584,400),(1590,300)],62,sk),([(1380,560),(1490,540),(1570,500),(1596,430)],56,pn)))
        o+=ln((1236,690),(1228,796),15,gd)+ln((1304,690),(1310,796),15,gd)+ln((1228,790),(1186,798),12,gd)+ln((1310,790),(1268,798),12,gd)
        o+=path('M1120 250 C1116 176 1236 158 1262 250 C1280 360 1330 430 1420 470 C1466 560 1400 716 1270 716 C1130 716 1060 600 1082 480 C1092 400 1122 340 1120 250Z',gd)
        o+=''.join(path(P((1088+i*30,410+a),(1118+i*30,452+a),(1146+i*30,410+a)),h((226,120,34))) for a in(0,) for i in range(6))+path('M1100 372 C1140 392 1240 392 1284 366 L1306 418 C1230 440 1140 438 1084 424Z',h((226,120,34)))
        o+=path('M1180 520 C1240 480 1350 500 1372 560 C1330 640 1220 640 1180 520Z',h((226,120,34)))+''.join(rb([(1206+i*14,536+i*24),(1270+i*10,556+i*22),(1346-i*14,556+i*20)],5,5,gd) for i in range(3))
        o+=''.join(f'<circle cx="{x}" cy="{y}" r="{z}" fill="{rd}"/>' for x,y,z in((1136,176,26),(1180,150,32),(1226,168,26)))+path('M1120 176 H1246 V204 H1120Z',rd)+path('M1126 270 C1096 284 1100 346 1126 350 C1150 346 1152 284 1146 270Z',rd)
        o+=path(P((1126,216),(1052,250),(1126,272)),h((240,132,30)))+f'<circle cx="1168" cy="232" r="21" fill="{p}"/><circle cx="1162" cy="233" r="10" fill="{k}"/>'
        return o
elif state=='hatfield':
    BG,INK,PALE=(176,182,228),(32,28,58),(255,247,230);PIG,PIG2,GRN,MID,FAR,RIV,RED=(250,142,160),(222,92,122),(34,106,76),(86,150,104),(138,176,158),(70,164,150),(206,58,54);b,k,p,pg,p2,g1,g2,g3,rv,rd=map(h,(BG,INK,PALE,PIG,PIG2,GRN,MID,FAR,RIV,RED))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('威廉姆森',(480,814,1054,964),60),'2024','RUN50 1'
    PANELS=[(RED,PALE),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f,t='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}" {t}/>'
        o=f'<circle cx="960" cy="210" r="92" fill="{h((252,196,84))}"/>'
        # Appalachian ridges with the morning fog lying between them
        o+=path('M0 400 C120 330 260 330 380 380 C520 300 700 300 820 370 C960 290 1120 280 1260 350 C1400 300 1500 310 1600 350 V800 H0Z',g3)
        o+=''.join(path(P(*ribbon_pts([(x,y),(x+l/2,y-8),(x+l,y)],26)),p) for x,y,l in((420,420,330),(900,404,300)))
        o+=path('M0 500 C160 420 320 430 470 480 C620 420 800 430 930 480 C1080 410 1300 420 1600 470 V800 H0Z',g2)+''.join(path(P(*ribbon_pts([(x,y),(x+l/2,y-7),(x+l,y)],22)),p) for x,y,l in((560,508,260),(880,536,220)))
        # the river that kept the two families apart
        o+=path('M0 640 C160 600 300 610 420 660 L470 800 H0Z',g1)+path('M1600 620 C1440 590 1290 610 1180 660 L1130 800 H1600Z',g1)+path('M420 660 C560 640 1040 640 1180 660 L1130 800 H470Z',rv)+''.join(rb([(x,y),(x+40,y-7),(x+84,y)],4,4,p) for x,y in((520,724),(690,756),(900,716),(1010,768),(620,690)))
        # swinging bridge: two towers, a sagging deck, ropes
        dk=spline([(390,610),(600,648),(800,660),(1000,648),(1210,610)]);tp=spline([(400,420),(600,548),(800,580),(1000,548),(1200,420)])
        for i in range(8,len(dk)-8,13):j=int(i*len(tp)/len(dk));o+=ln(dk[i],tp[j],5,k)
        for x in(400,1200):o+=ln((x-26,690),(x-20,404),18,h((116,70,42)))+ln((x+26,690),(x+20,404),18,h((116,70,42)))+ln((x-30,430),(x+30,430),16,h((116,70,42)))
        # the pig that started it all, right in the middle
        o+=''.join(path(rect(x,590,x+34,654),f)+path(rect(x,636,x+34,656),k) for x,f in((700,p2),(856,p2),(736,pg),(894,pg)))
        o+=rb([(936,500),(972,476),(990,500),(966,514),(958,484),(1000,462)],13,7,p2)
        o+=el(812,530,146,92,pg)+el(686,500,82,76,pg)+path(P((668,440),(640,372),(716,408)),p2)+path(P((720,436),(736,368),(780,424)),p2)
        o+=el(636,520,42,36,p2)+el(622,520,7,12,k)+el(648,520,7,12,k)+el(662,478,10,11,k)+el(715,482,10,11,k)+el(665,474,3.4,3.6,p)+el(718,478,3.4,3.6,p)+rb([(640,566),(668,576),(696,562)],7,7,k)+el(742,528,20,13,h((255,176,186)))
        o+=path(ribbon(tp,np.full(len(tp),9)),k)+path(ribbon(dk,np.full(len(dk),24)),h((160,104,62)))+''.join(ln((x,y-11),(x,y+11),4,k) for x,y in dk[4::7])
        # one family on each bank: black beard, cream shirt and braces; white beard, grey hat and black coat
        def man(x,y,coat,hat,beard,long,s):
            X=lambda v:x+s*v;sk=h((240,186,146));q=path(f'M{X(-150)} 800 C{X(-150)} {y+190} {X(-96)} {y+150} {X(0)} {y+146} C{X(96)} {y+150} {X(150)} {y+190} {X(150)} 800Z',coat)
            if coat==p:q+=ln((X(-70),y+160),(X(-62),800),20,h((116,70,42)))+ln((X(70),y+160),(X(62),800),20,h((116,70,42)))
            else:q+=path(P((X(-40),y+150),(X(0),800),(X(40),y+150)),p)
            q+=el(x,y+40,74,86,sk)+path(f'M{X(-76)} {y+40} C{X(-84)} {y+130} {X(-50)} {y+long} {X(0)} {y+long+24} C{X(50)} {y+long} {X(84)} {y+130} {X(76)} {y+40} C{X(50)} {y+76} {X(30)} {y+62} {X(0)} {y+62} C{X(-30)} {y+62} {X(-50)} {y+76} {X(-76)} {y+40}Z',beard)
            q+=rb([(X(-44),y+78),(X(-20),y+64),(X(0),y+74),(X(20),y+64),(X(44),y+78)],10,10,h((44,28,30)) if y>450 else h((206,206,214)))+el(X(8),y+50,14,18,h((224,154,116)))
            q+=el(X(-20),y+22,8,9,k)+el(X(36),y+22,8,9,k)+ln((X(-40),y+2),(X(-6),y+10),9,k)+ln((X(22),y+10),(X(56),y+2),9,k)
            return q+path(f'M{X(-66)} {y-2} C{X(-70)} {y-90} {X(-40)} {y-112} {X(0)} {y-92} C{X(40)} {y-112} {X(70)} {y-90} {X(66)} {y-2}Z',hat)+path(f'M{X(-132)} {y-16} C{X(-60)} {y+22} {X(60)} {y+22} {X(132)} {y-16} C{X(60)} {y-6} {X(-60)} {y-6} {X(-132)} {y-16}Z',hat,f'stroke="{hat}" stroke-width="14" stroke-linejoin="round"')+rb([(X(-66),y-24),(x,y-12),(X(66),y-24)],18,18,rd)
        return o+man(190,470,p,k,h((74,48,44)),150,1)+man(1410,440,k,h((118,114,136)),h((246,246,250)),262,-1)
elif state=='derby21':
    BG,INK,PALE=(250,218,48),(28,40,98),(255,249,232);RED,BAY,DBAY,RIV,CITY1,CITY2=(214,62,50),(150,84,50),(112,58,36),(62,128,196),(150,160,150),(112,126,140);b,k,p,rd,by,db,rv,c1,c2=map(h,(BG,INK,PALE,RED,BAY,DBAY,RIV,CITY1,CITY2))
    TITLE=('肯塔基',(54,54,690,300),INK,16);CITY,YEAR,NO=('路易斯维尔',(446,824,1088,954),40),'2021','RUN50 1'
    PANELS=[(RED,PALE),(INK,PALE),(RIV,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f);ln=lambda a,c,w,f:path(ribbon(np.array([a,c],float),np.full(2,w)),f);el=lambda x,y,a,c,f:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{f}"/>'
        o=''
        # heavy cloud and rain
        for x,y,z in((878,156,.86),(1076,112,.72)):o+=''.join(el(x+a*z,y+c*z,r_*z,r_*z*.8,c1) for a,c,r_ in((-80,10,60),(0,-16,80),(84,8,62)))+path(rect(x-120*z,y+10*z,x+130*z,y+56*z),c1)
        # Louisville across the river
        for x,w,t in((90,70,470),(176,58,420),(246,80,500),(340,66,392),(424,74,468),(512,52,430),(576,84,506),(674,60,446),(748,76,496)):o+=path(rect(x,t,x+w,690),c2 if t%4 else c1)+''.join(path(rect(x+12+u*22,t+18+v*34,x+22+u*22,t+34+v*34),b) for u in range(int((w-14)//22)) for v in range(4))
        o+=el(373,392,33,30,c2)+ln((373,366),(373,338),6,c2)
        # river and the red arches of the medal
        o+=path(rect(-20,676,1620,820),rv)+''.join(rb([(x,y),(x+44,y-7),(x+92,y)],4,4,p) for x,y in((70,760),(300,776),(520,752),(760,772),(930,748)))
        for i in range(4):
            x=10+i*250;a=[(x+125-118*math.cos(t),672-112*math.sin(t)) for t in np.linspace(0,math.pi,24)];o+=path(ribbon(np.array(a),np.full(24,17)),rd)+''.join(ln((x+u,672),(x+u,672-112*math.sin(math.acos((125-u)/118))),6,rd) for u in(50,88,125,162,200))+path(rect(x-9,664,x+18,742),h((120,112,104)))
        o+=path(rect(-20,662,1040,682),rd)
        # the horse that calls itself a legendary runner: club vest, visor, dark glasses
        o+=path('M1180 800 C1210 730 1236 660 1222 590 L1400 190 C1520 250 1600 420 1620 560 V820 H1180Z',by)
        o+=path('M1356 150 C1480 160 1580 290 1624 430 V560 C1590 430 1500 300 1396 244Z',db)
        o+=path(P((1290,196),(1300,62),(1356,160)),by)+path(P((1352,188),(1382,58),(1426,178)),by)+path(P((1308,170),(1310,100),(1338,160)),db)
        o+=path('M1262 190 C1230 250 1130 380 1040 470 C1000 512 1000 566 1036 590 C1076 614 1124 604 1160 584 C1216 606 1300 606 1360 560 C1440 496 1440 300 1400 190 C1366 140 1300 144 1262 190Z',by)
        o+=path('M1040 470 C1000 512 1000 566 1036 590 C1076 614 1124 604 1160 584 C1150 540 1100 480 1060 450Z',db)+el(1050,520,12,18,k)+rb([(1046,574),(1090,568),(1138,548)],8,6,k)+path(P((1236,246),(1268,230),(1150,420),(1112,432)),p)
        o+=path('M1176 820 C1190 740 1228 690 1240 640 C1340 690 1480 650 1620 560 V820Z',k)
        for d_ in(0,62,124):o+=path(ribbon(np.array([(1190+j*48,720+d_-(j%2)*38-j*9) for j in range(10)],float),np.full(10,24)),b)
        o+=el(1290,716,44,44,b)+el(1290,716,34,34,k)+path(P((1290,690),(1300,712),(1320,716),(1300,722),(1290,744),(1280,722),(1260,716),(1280,712)),b)
        o+=path('M1236 224 C1290 262 1370 262 1424 226 L1432 270 C1370 306 1280 304 1222 262Z',k)+path('M1226 252 C1180 262 1120 300 1088 340 C1140 320 1200 312 1250 318 L1262 274Z',p,f'stroke="{k}" stroke-width="9" stroke-linejoin="round"')
        o+=path('M1196 330 C1240 312 1300 316 1330 336 C1334 384 1300 412 1260 408 C1220 404 1194 372 1196 330Z',k)+ln((1326,344),(1414,330),14,k)+rb([(1220,346),(1240,336),(1262,338)],9,6,p)
        rr=np.random.default_rng(408)
        for i in range(70):
            x,y=rr.uniform(20,1600),rr.uniform(20,760)
            if x<730 and y<330:continue
            o+=ln((x,y),(x-13,y+44),5,p if i%3 else rv)
        return o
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
        # the golden pig with wings, leaping
        q=''
        q+=rb([(826,330),(790,300),(806,262),(836,276),(822,306),(784,296),(764,262)],15,11,k)+rb([(826,330),(790,300),(806,262),(836,276),(822,306),(784,296),(764,262)],6,3,g)
        wing=lambda X,Y,S,f:path(f'M{X} {Y} C{X-70*S} {Y-60*S} {X-96*S} {Y-170*S} {X-50*S} {Y-236*S} C{X-34*S} {Y-196*S} {X-16*S} {Y-186*S} {X+4*S} {Y-232*S} C{X+20*S} {Y-186*S} {X+40*S} {Y-178*S} {X+66*S} {Y-206*S} C{X+74*S} {Y-150*S} {X+90*S} {Y-136*S} {X+118*S} {Y-146*S} C{X+112*S} {Y-76*S} {X+84*S} {Y-20*S} {X+50*S} {Y+10*S}Z',f)
        q+=wing(1060,262,1.02,k)+wing(1062,246,.84,sk)
        for a,c in(((884,420),(812,500)),((956,446),(912,540)),((1150,440),(1226,512)),((1094,452),(1138,548))):q+=ln(a,c,62,k)+ln(a,c,40,g)+el(c[0],c[1],31,27,k)
        q+=el(1010,360,206,142,k)+el(1010,360,188,124,g)
        q+=path('M850 408 C920 470 1080 476 1160 420 C1110 490 920 500 850 408Z',h((222,140,34)))
        q+=path('M1150 252 L1158 160 L1232 214Z',k)+path('M1166 236 L1171 184 L1214 214Z',pk)+path('M1246 212 L1300 146 L1322 236Z',k)+path('M1262 214 L1294 174 L1306 228Z',pk)
        q+=el(1232,318,128,116,k)+el(1232,318,111,99,g)
        q+=el(1326,352,58,54,k)+el(1328,352,43,39,pk)+el(1316,350,8,14,k)+el(1342,350,8,14,k)
        q+=rb([(1220,404),(1254,420),(1290,408)],9,9,k)+el(1160,366,20,14,pk)
        # swimming goggles and a snorkel: the day the pigs turned into fish
        q+=ln((1112,284),(1200,282),20,k)+path(rect(1184,246,1338,322),k)+path(rect(1198,259,1256,309),sk)+path(rect(1268,259,1324,309),sk)+el(1230,286,11,13,k)+el(1300,286,11,13,k)+ln((1206,270),(1222,264),5,p)+ln((1276,270),(1292,264),5,p)
        q+=rb([(1288,416),(1386,410),(1404,300),(1400,150)],30,30,k)+rb([(1288,416),(1386,410),(1404,300),(1400,156)],14,14,h((226,44,60)))
        q+=wing(1000,300,1.12,k)+wing(1002,282,.92,p)+rb([(984,246),(966,190),(968,140)],7,5,k)+rb([(1024,250),(1016,190),(1014,150)],7,5,k)+rb([(1064,262),(1068,204),(1074,166)],7,5,k)
        o+=f'<g transform="translate(38 44) rotate(-9 1080 360)">{q}</g>'
        # water thrown up under the feet
        for x,y,z in((800,610,13),(846,656,18),(900,604,10),(1210,690,15),(1180,640,11),(1300,668,13),(980,640,12),(1060,676,16)):o+=path(f'M{x} {y-z*2} C{x+z*1.5} {y-z*.2} {x+z} {y+z} {x} {y+z} C{x-z} {y+z} {x-z*1.5} {y-z*.2} {x} {y-z*2}Z',k)+path(f'M{x} {y-z*1.2} C{x+z*.9} {y} {x+z*.6} {y+z*.6} {x} {y+z*.6} C{x-z*.6} {y+z*.6} {x-z*.9} {y} {x} {y-z*1.2}Z',sk)
        return o
elif state=='greer':
    BG,INK,PALE=(250,222,116),(28,38,92),(255,249,230);BLU,GRN,COR=(52,86,190),(62,150,92),(232,92,60);b,k,p,bl,gr,co=map(h,(BG,INK,PALE,BLU,GRN,COR));mu,dm,mz=h((112,118,158)),h((78,84,126)),h((240,226,206))
    TITLE=('南卡',(54,54,610,318),INK,34);CITY,YEAR,NO=('格里尔',(498,814,1036,964),90),'2024','RUN50 18'
    PANELS=[(BLU,PALE),(INK,PALE),(GRN,PALE)];BAND,LINE=INK,PALE
    def art():
        rb=lambda q,w0,w1,f:path(ribbon(spline(q),np.linspace(w0,w1,len(spline(q)))),f)
        o=f'<circle cx="800" cy="210" r="120" fill="{co}"/>'
        o+=f'<path d="M0 620 C260 570 520 600 800 590 C1100 580 1360 560 1600 600 V800 H0Z" fill="{gr}"/>'
        for x,z,f in((120,.8,p),(700,.62,p),(1460,.86,p)): # little houses of the neighbourhood
            y=612;o+=path(rect(x-90*z,y-90*z,x+90*z,y),f)+path(P((x-112*z,y-86*z),(x,y-176*z),(x+112*z,y-86*z)),bl)+path(rect(x-18*z,y-52*z,x+18*z,y)+' '+rect(x-66*z,y-62*z,x-34*z,y-30*z)+' '+rect(x+34*z,y-62*z,x+66*z,y-30*z),k)
        o+=f'<path d="M0 690 C300 650 1200 640 1600 680 V800 H0Z" fill="{h((92,98,128))}"/>'+path(' '.join(P((x,722),(x+70,720),(x+74,731),(x+4,733)) for x in range(20,1600,160)),b)
        # the man, heels in the ground, pulling
        o+='<g transform="translate(450 738) scale(.8) translate(-450 -738)">'+rb([(350,560),(410,620),(470,690)],50,40,k)+rb([(330,560),(350,640),(384,724)],52,40,k)+path(P((452,676),(520,664),(528,690),(470,712)),co)+path(P((366,712),(446,712),(446,738),(366,738)),co)
        o+=path('M262 430 L384 418 C396 470 390 540 380 580 L292 580 C270 530 258 480 262 430Z',co)+path('M262 340 C254 290 300 262 346 276 C392 290 402 340 392 384 C380 420 300 424 276 396Z',h((255,214,172)))+path('M276 372 C316 388 360 384 398 366 C410 440 360 492 316 462 C288 442 276 410 276 372Z',p)+path('M244 340 C232 262 292 226 352 244 C392 258 404 300 402 318 L424 330 L420 344 L258 350Z',bl)+f'<circle cx="368" cy="352" r="8" fill="{k}"/>'
        o+=rb([(330,470),(430,496),(520,500)],40,30,co)+f'<circle cx="530" cy="500" r="22" fill="{h((255,214,172))}"/></g>'+rb([(514,548),(700,508),(886,452)],11,11,p)
        # the mule, sitting down
        o+=rb([(1380,690),(1440,700),(1490,650),(1480,600)],24,14,mu)+path('M1470 590 C1500 560 1500 520 1480 500 C1460 530 1456 560 1470 590Z',k)
        o+=path('M1040 420 C1120 380 1220 400 1290 460 C1400 540 1450 640 1400 740 H1120 C1060 680 1020 560 1040 420Z',mu)
        o+=rb([(1090,560),(1040,650),(960,728)],66,48,dm)+rb([(1130,600),(1100,680),(1050,738)],70,50,mu)+path(P((930,716),(990,716),(990,744),(916,744))+' '+P((1012,722),(1082,722),(1082,746),(1000,746))+' '+P((1230,718),(1330,718),(1330,746),(1210,746)),k)+rb([(1390,640),(1330,690),(1270,724)],90,46,dm)
        o+=path('M1010 210 C960 130 960 60 990 30 C1040 60 1066 130 1062 212Z',mu)+path('M1012 196 C984 140 980 90 994 62 C1022 92 1040 140 1042 198Z',h((244,170,160)))+path('M1080 220 C1090 130 1130 70 1172 58 C1184 110 1160 190 1120 240Z',mu)
        o+=path('M960 230 C1010 180 1110 190 1146 260 C1176 330 1150 400 1100 440 C1050 480 960 500 900 490 C840 480 830 420 870 380 C910 340 930 270 960 230Z',mu)+path('M872 378 C920 380 960 420 956 484 C930 494 890 492 870 480 C832 460 836 410 872 378Z',mz)+rb([(880,458),(910,452),(940,462)],9,9,k)+f'<circle cx="882" cy="420" r="8" fill="{k}"/>'
        o+=path('M1130 220 C1190 250 1230 330 1240 420 L1190 410 C1180 340 1160 280 1116 240Z',k)
        o+=f'<circle cx="1010" cy="300" r="34" fill="{p}"/><circle cx="1000" cy="308" r="14" fill="{k}"/>'+path(P((966,262),(1056,282),(1052,304),(968,288)),dm)+rb([(930,360),(980,400),(1040,420)],12,12,co)
        return o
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
        # T. rex: far leg, tail and body, near leg, head with open mouth
        o+=path('M1130 560 C1080 620 1090 660 1110 690 L1104 742 H1010 C1016 716 1040 706 1062 704 C1040 640 1040 560 1090 500Z',dg)
        o+=path('M1000 300 C1080 240 1150 250 1190 320 C1230 380 1300 400 1380 420 C1480 440 1560 400 1640 320 V420 C1580 520 1500 580 1400 600 C1330 660 1180 660 1100 600 C1020 540 980 440 1000 300Z',r)
        o+=path('M1010 380 C1040 470 1080 540 1160 590 C1110 590 1060 560 1030 510 C1006 470 1000 420 1010 380Z',h((226,214,120)))
        o+=path(' '.join(f'M{u} {v} l{w} {q} l-44 -8Z' for u,v,w,q in((1196,328,-10,84),(1256,384,-14,86),(1322,410,-10,84),(1392,426,-4,76),(1462,426,4,64),(1528,402,10,54))),dg)
        o+=path('M1180 470 C1290 440 1390 500 1380 590 C1374 640 1330 650 1310 672 L1330 742 H1196 C1204 712 1232 704 1256 702 C1250 670 1220 650 1190 610 C1150 560 1150 490 1180 470Z',r)
        o+=path(' '.join(P((u,742),(u-16,722),(u+18,724)) for u in(1210,1244,1278,1026,1056)),p)
        o+=path('M800 196 C820 140 880 130 930 120 C960 84 1030 82 1080 110 C1140 140 1160 200 1150 260 C1140 330 1080 380 1020 372 C960 370 880 372 826 350 C816 336 820 322 832 314 C890 316 940 296 966 262 C900 270 830 262 806 240 C796 226 796 210 800 196Z',r)
        o+=path('M826 250 C880 266 930 268 972 256 C950 300 900 318 838 316Z',h((176,34,48)))+path(' '.join(P((u,v),(u+20,v+3),(u+9,v+27)) for u,v in((824,246),(852,254),(880,259),(908,261),(936,259))),p)+path(' '.join(P((u,v),(u+17,v-2),(u+8,v-22)) for u,v in((846,318),(872,317),(898,311),(922,302))),p)
        o+=f'<circle cx="990" cy="166" r="27" fill="{p}"/><circle cx="982" cy="172" r="12" fill="{k}"/><path d="M954 138 L1022 126 L1026 146Z" fill="{dg}"/><circle cx="832" cy="196" r="8" fill="{k}"/>'
        o+=path(ribbon(spline([(1050,470),(1000,500),(960,500),(936,476)]),np.linspace(40,18,len(spline([(1050,470),(1000,500),(960,500),(936,476)])))),r)+path(P((944,484),(916,478),(938,464))+' '+P((950,494),(924,502),(938,480)),p)
        # magnolia branch in the corner
        q=spline([(1620,60),(1500,96),(1390,86),(1290,130)]);o+=path(ribbon(q,np.linspace(20,7,len(q))),k)+flower(1300,140,1,-60)+flower(1392,92,1.1,160)+flower(1480,104,.95,10)+flower(1560,78,1.2,170)+flower(1560,250,.01,0)
        for u,v,t in((1250,250,30),(740,420,-20),(1500,330,60)):o+=f'<path d="M0 0 C-14 -12 -12 -32 0 -42 C12 -32 14 -12 0 0Z" fill="{p}" transform="translate({u} {v}) rotate({t})"/>'
        return o
elif state=='oak-island':
    BG,INK,PALE=(240,184,190),(18,44,62),(255,244,230);GRN,LIM,YEL=(34,122,78),(176,214,74),(250,196,70);b,k,p,r,lm,y_=map(h,(BG,INK,PALE,GRN,LIM,YEL))
    TITLE=('北卡',(54,54,610,318),INK,34);CITY,YEAR,NO=('橡树岛',(498,814,1036,964),90),'2024','RUN50 16'
    PANELS=[(GRN,PALE),(INK,PALE),(YEL,INK)];BAND,LINE=INK,PALE
    def art():
        X=np.arange(-20,1641,10);o=f'<circle cx="1180" cy="290" r="190" fill="{y_}"/>'
        for x0,x1,y0 in((800,1010,210),(1370,1560,150),(90,330,430)):o+=f'<path d="M{x0} {y0} Q{(x0+x1)/2} {y0-34} {x1} {y0} Q{(x0+x1)/2} {y0+12} {x0} {y0}Z" fill="{p}"/>'
        for x,yy,z in((660,330,1),(606,396,.6)):o+=path(ribbon(spline([(x-46*z,yy-16*z),(x-22*z,yy-22*z),(x,yy),(x+22*z,yy-22*z),(x+46*z,yy-16*z)]),[9*z]),k) # gulls
        # lighthouse: grey, white, black, straight like the real one
        o+=path(rect(1122,566,1238,800),h((150,156,160)))+path(rect(1122,330,1238,566),p)+path(rect(1122,150,1238,330),k)+path(rect(1104,140,1256,162),k)+path(rect(1136,92,1224,142),y_)+path(' '.join(rect(x,92,x+8,142) for x in(1136,1176,1216)),k)+path(P((1124,94),(1180,56),(1236,94)),k)
        # octopus in front: the head beside the tower, arms round it
        arms=[[(900,640),(980,560),(1080,530),(1200,500),(1276,452),(1258,396),(1210,404)],[(900,680),(1000,650),(1120,650),(1250,620),(1330,560),(1352,486),(1312,452),(1280,484)],[(860,720),(980,742),(1120,724),(1260,720),(1380,690),(1450,620),(1436,560),(1392,566)],[(780,700),(690,720),(610,690),(570,620),(590,560),(636,566),(632,606)],[(760,660),(660,640),(600,560),(520,540),(460,590),(484,636),(520,622)],[(800,740),(700,770),(560,760),(440,720),(380,660),(330,670),(340,712)]]
        L=[]
        for q in arms:
            s=spline(q);w=np.linspace(62,16,len(s));L.append(path(ribbon(s,w),r))
            for i in range(26,len(s)-8,13):L.append(f'<circle cx="{s[i][0]:.1f}" cy="{s[i][1]+w[i]*.16:.1f}" r="{max(3,w[i]*.17):.1f}" fill="{lm}"/>')
        o+=''.join(L)
        o+=f'<path d="M720 700 C690 620 700 560 740 530 C690 470 690 370 780 330 C880 290 990 340 1000 440 C1004 490 980 520 956 540 C1000 580 990 660 950 710 C880 760 780 760 720 700Z" fill="{r}"/>'
        o+=''.join(f'<circle cx="{x}" cy="{yy}" r="{q}" fill="{lm}"/>' for x,yy,q in((800,372,15),(868,352,20),(930,392,13),(760,430,10)))
        o+=''.join(f'<circle cx="{x}" cy="570" r="30" fill="{p}"/><circle cx="{x+9}" cy="574" r="13" fill="{k}"/>' for x in(794,896))+path(ribbon(spline([(818,636),(848,652),(880,636)]),[9]),k)
        o+=path(P(*zip(X,742+9*np.sin(X/46)),(1640,820),(-20,820)),h((38,132,150)))+path(P(*zip(X,764+7*np.sin(X/38+2)),(1640,820),(-20,820)),k)+path(' '.join([wave(760,60,420,0,8),wave(752,620,880,1,8),wave(758,1290,1560,2,8)]),p)
        return o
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
        o=f'<circle cx="1230" cy="372" r="292" fill="{r}"/>'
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
        o=f'<circle cx="1176" cy="396" r="296" fill="{p}"/>';q=np.linspace(-20,1640,300)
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
        o=f'<circle cx="1392" cy="214" r="92" fill="{r_}"/>'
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
        o=f'<circle cx="1210" cy="206" r="96" fill="{p}"/>'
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
        o=f'<circle cx="1180" cy="420" r="196" fill="{s_}"/>'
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
        o=f'<circle cx="860" cy="596" r="170" fill="{s_}"/>'
        o+=path(P((-20,610),(1620,610),(1620,820),(-20,820)),k)
        o+=path(' '.join(rect(860-w,y,860+w,y+9) for y,w in((628,150),(652,118),(676,132),(700,84))),s_)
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
        return o
elif state=='buckeye':
    BG,INK,PALE=(216,78,100),(54,20,50),(255,236,204);SUN,CACT=(252,166,58),(18,88,84);b,k,p,s_,m=map(h,(BG,INK,PALE,SUN,CACT))
    TITLE=('亚利桑那',(48,52,868,308),PALE,34);CITY,YEAR,NO=('巴克艾',(476,814,1058,964),70),'2026','RUN50 29'
    PANELS=[(INK,PALE),(SUN,INK),(INK,PALE)];BAND,LINE=INK,PALE
    # the race ran down to an airfield while skydivers came down on it
    def art():
        o=f'<circle cx="1010" cy="606" r="196" fill="{s_}"/>'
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
        o=f'<circle cx="1180" cy="372" r="286" fill="{s_}"/>'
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
words(YEAR,EN,(58,816,350,956),PANELS[0][1],22);words(CITY[0],CN,CITY[1],PANELS[1][1],CITY[2],3);words(NO,EN,(1172,816,1554,956),PANELS[2][1],16)
noise=lambda sx,sy=None:(lambda n:(n-n.mean())/n.std())(cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),sx,sigmaY=sy or sx))
if state=='san-antonio': # dry adobe: blotches, grit and worn ink
    a+=(noise(38)*5+noise(9)*3.5)[...,None];g=noise(1.9);sp=np.clip((g-2.35)*2,0,.75);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None];a+=(noise(1.2)*4)[...,None]
elif state=='nashville': # record grooves round the pick, fine press grain
    yy,xx=np.mgrid[0:782*Q,0:W*Q];r=np.hypot(xx/Q-C[0],yy/Q-C[1]);g=np.sin(r*2*np.pi/7)*3.4+np.sin(r*2*np.pi/61)*2.6
    g*=.55+.9*np.abs(np.cos(np.arctan2(yy/Q-C[1],xx/Q-C[0])*2+.5))**3;a[:782*Q]+=g[...,None]*1.25;a+=(noise(1.3)*2.4+noise(30)*2)[...,None]
elif state=='chicago': # coarse print dots, denser towards the lake
    yy,xx=np.mgrid[0:H*Q,0:W*Q];u,v=(xx+yy)/Q/9,(xx-yy)/Q/9;d=np.sin(u*np.pi)*np.sin(v*np.pi);a+=(np.clip(d*3-1.1,-1,1)*(3.2+4.2*yy/(H*Q)))[...,None]+(noise(1.3)*2.2+noise(34)*1.8)[...,None]
elif state=='st-joseph': # kraft paper: short fibres and flecks
    a+=(noise(7,1.1)*2.6+noise(1.1,7)*2.6+noise(30)*2.4+noise(1.2)*2)[...,None];g=noise(2.6,1.2);sp=np.clip((g-2.7)*1.6,0,.5);a=a*(1-sp[...,None])+np.array((120,82,30))*sp[...,None]
elif state=='anchorage': # frost: long pale scratches and snow specks
    n=noise(1.1,16)+noise(16,1.1);a+=(n*2.2+noise(40)*2.5+noise(1.2)*1.8)[...,None];g=noise(2.2);sp=np.clip((g-2.5)*2,0,.8);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None]
elif state=='denver': # sandstone: soft sloping layers and coarse grit
    n=noise(2,40);n=cv2.warpAffine(n.astype('float32'),cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),14,1.4),(n.shape[1],n.shape[0]));a+=(n*3.2+noise(1.3)*4.2+noise(30)*2)[...,None]
elif state=='atlanta': # peach skin: fine soft fuzz with cloudy patches
    a+=(noise(.8)*5+noise(5)*3+noise(60)*3.2)[...,None]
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
elif state=='atlantic-city': # card-table felt
    a+=(noise(3,.9)*2.6+noise(.9,3)*2.6+noise(.8)*3+noise(36)*2)[...,None]
elif state=='louisville': # oak barrel: broad upright grain, darker rings
    a+=(noise(1.4,60)*4+noise(12,90)*3+noise(1)*2.4)[...,None]
elif state=='orlando': # orange peel: small soft dimples
    n=noise(2.2);a+=(noise(.9)*2.4+noise(60)*3)[...,None]-np.clip(n-n.std()*1.1,0,None)[...,None]*5
elif state=='pittsburgh': # brushed steel: long level scratches and a few rivet-dark specks
    n=rnd.normal(0,1,a.shape[:2]).astype('float32');a+=(cv2.blur(n,(91,1))*26+noise(80)*2.2-np.clip(noise(4)-1.5,0,None)*16)[...,None]
elif state=='green-bay': # mown grass: wide light and dark stripes, fine blades
    w_=np.floor((np.arange(a.shape[1])+noise(40)*5)/92)%2;n=rnd.normal(0,1,a.shape[:2]).astype('float32');a+=(w_*5-2.5+cv2.blur(n,(1,15))*15+noise(60)*1.6)[...,None]
elif state=='grand-rapids': # glowing embers: soft warm breath, a few bright sparks
    a+=(noise(90)*3.2+rnd.normal(0,1.6,a.shape[:2]))[...,None];a+=np.clip(noise(4)-1.75,0,None)[...,None]*np.array([46,26,4],'float32')
elif state=='keene': # dry leaves: fine branching veins on rough paper
    n=rnd.normal(0,1,a.shape[:2]).astype('float32');v=np.abs(noise(26));a+=(np.clip(.06-v,0,None)*150+cv2.GaussianBlur(n,(0,0),1.1)*7+noise(70)*1.8)[...,None]
elif state=='wuhan17': # a wet steel plate: fine brushing one way, and long runs of water
    n=rnd.normal(0,1,a.shape[:2]).astype('float32');a+=(cv2.GaussianBlur(n,(0,0),sigmaX=26*Q/4,sigmaY=.6)*16+np.clip(cv2.GaussianBlur(rnd.normal(0,1,a.shape[:2]).astype('float32'),(0,0),sigmaX=1.1*Q,sigmaY=42*Q)*26-1.1,0,2.2)*5+noise(90)*2.2)[...,None]
elif state=='changzhi17': # clay baked dry by the sun: cells with fine cracks between them
    hh,ww=a.shape[0]//2,a.shape[1]//2;s_=23*Q/2;gy,gx=np.mgrid[:hh,:ww].astype('float32');c1=np.full((hh,ww),1e9,'float32');c2=c1.copy();ci=np.zeros((hh,ww),'float32')
    jx,jy,jt=(rnd.uniform(0,1,(200,300)).astype('float32') for _ in range(3));iy,ix=(gy//(3*s_)).astype(int),(gx//(3*s_)).astype(int)
    for v in(-1,0,1):
        for u in(-1,0,1):
            r_,q_=(iy+v)%200,(ix+u)%300;d_=np.hypot((ix+u+jx[r_,q_])*3*s_-gx,(iy+v+jy[r_,q_])*3*s_-gy);n_=d_<c1;c2=np.where(n_,c1,np.minimum(c2,d_));ci=np.where(n_,jt[r_,q_],ci);c1=np.where(n_,d_,c1)
    a+=(cv2.resize((ci-.5)*7-11*(c2-c1<1.5*Q/2),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)+noise(1)*2.4+noise(60)*2)[...,None]
elif state=='hefei17': # tissue paper folded and opened again: a few straight soft creases and fine fibres
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];f_=noise(1.1)*3
    for c_,s_,o_ in((1,.18,210),(1,.18,760),(1,.18,1290),(-.2,1,260),(-.2,1,640),(.7,.7,900),(-.7,.7,-120)):
        d_=(xx*c_+yy*s_)/Q-o_;f_=f_+np.exp(-(d_/2.2)**2)*8-np.exp(-((d_-6)/7)**2)*6
    a+=(f_+noise(40)*2.4)[...,None]
elif state=='ordos17': # sand combed by the wind: soft uneven ripples that bend
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];w_=noise(70)*16+noise(26)*4;r_=np.sin((yy*1.0+xx*.22+w_*Q)*2*np.pi/(13*Q));a+=(r_*3.4+np.clip(r_-.7,0,1)*9+noise(.9)*3+noise(60)*2)[...,None]
elif state=='yuanan': # silk: fine slanting threads with a slow sheen
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');s_=np.sin((xx*.5+yy)/(330*Q)*6.28+noise(120)*.5);a+=(np.sin((xx+yy*2.6)*2*np.pi/(5*Q))*2.6+np.sin((xx*2.6-yy)*2*np.pi/(6*Q))*1.5+s_*4.5+noise(.9)*1.8)[...,None]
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
elif state=='xiangyang': # old wall brick: faint mortar lines, each brick a touch lighter or darker
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];rw=yy//(23*Q);cx_=xx+(rw%2)*29*Q;cl=cx_//(58*Q);t_=rnd.normal(0,3.4,(200,200))[rw%200,cl%200];f=np.where((yy%(23*Q)<1.6*Q)|(cx_%(58*Q)<1.6*Q),-9,t_)
    a+=(f+noise(1)*2.6+noise(26)*2)[...,None]
elif state=='harbin26': # river ice: thin pale cracks running through the ink
    c_=noise(70);e_=noise(44);a+=(noise(1)*2.2+noise(30)*1.8)[...,None]+(((np.abs(c_)<.016)|(np.abs(e_)<.01))*15)[...,None]
elif state=='xining': # salt print: coarse white crystals over soft tide marks
    c_=noise(1.1);a+=(noise(1)*2.4+noise(40)*2.2)[...,None]+((c_>np.quantile(c_,.985))*16)[...,None]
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
elif state=='tulsa': # old asphalt: hard grit and pale chips
    a+=(noise(.7)*5+noise(2.2)*2.6+noise(55)*2.2)[...,None];g=noise(1.5);sp=np.clip((g-2.7)*1.6,0,.45);a=a*(1-sp[...,None])+np.array(PALE)*sp[...,None]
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
else: # laid paper: long fibres, clean ink
    a+=(noise(26,.9)*3.2+noise(.9,20)*1.8+noise(1.4)*2.2)[...,None]
for x0,y0,x1,y1 in((12,12,W-12,17),(12,12,17,983),(W-17,12,W-12,983)):R(x0,y0,x1,y1,LINE)
for x0,y0,x1,y1 in((0,0,W,12),(0,0,12,H),(W-12,0,W,H),(0,988,W,H)):R(x0,y0,x1,y1,BAND)
R(12,983,W-12,988,LINE)
Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W,H),Image.LANCZOS).save(out)
