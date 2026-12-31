"""Cartoon drawing of the 2023 Marshall University Marathon medal: a bison head in front of the football stands, bronze ring."""
from cartoon_medal import K,arc,save,star
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';D,H,L='#8a4b22','#5f3115','#c98146'
crowd=''.join(f'<circle cx="{x+(j%2)*13}" cy="{y+j*26}" r="10" fill="{("#fff","#ffd23f","#ef5a4c")[(i+j)%3]}"/>' for a,y in((178,440),(668,440)) for i,x in enumerate(range(a,a+150,26)) for j in range(4))
save(f'''<defs><clipPath id="c"><circle cx="500" cy="500" r="352"/></clipPath><path id="t" d="M112 500 A388 388 0 0 1 888 500"/><path id="b" d="M56 500 A444 444 0 0 0 944 500"/></defs>
<circle cx="500" cy="500" r="480" fill="#e08a3c" stroke="{K}" stroke-width="20"/><circle cx="500" cy="500" r="352" fill="#8fd6f5"/>
<g clip-path="url(#c)"><path d="M130 420 H350 V566 H130Z M650 420 H870 V566 H650Z" fill="#46557a" {o}/>{crowd}<path d="M130 566 H870 V880 H130Z" fill="#2f9e5b" {o}/><path d="M240 566 L190 880 M760 566 L810 880 M130 690 H870" stroke="#fff" stroke-width="10"/></g>
<circle cx="500" cy="500" r="352" fill="none" stroke="{K}" stroke-width="16"/>
<path d="M322 400 C236 404 180 350 190 236 C222 300 270 322 346 318Z M678 400 C764 404 820 350 810 236 C778 300 730 322 654 318Z" fill="#fff3d6" {o}/>
<path d="M330 430 C286 420 262 440 246 474 C284 496 318 492 346 474Z M670 430 C714 420 738 440 754 474 C716 496 682 492 654 474Z" fill="{H}" {o}/>
<path d="M300 330 C330 212 420 186 500 188 C580 186 670 212 700 330 C716 410 690 440 684 500 C676 560 640 590 634 650 C624 722 560 744 500 744 C440 744 376 722 366 650 C360 590 324 560 316 500 C310 440 284 410 300 330Z" fill="{D}" {o}/>
<path d="M300 330 C330 212 420 186 500 188 C580 186 670 212 700 330 C706 366 700 396 694 420 L650 372 L632 424 L588 360 L560 420 L500 350 L440 420 L412 360 L368 424 L350 372 L306 420 C300 396 294 366 300 330Z" fill="{H}" {o}/><path d="M376 262 q34 -34 80 -34 M536 226 q44 0 82 30" fill="none" stroke="{L}" stroke-width="13" stroke-linecap="round"/>
<path d="M352 462 L446 500 M648 462 L554 500" stroke="{K}" stroke-width="20" stroke-linecap="round"/><circle cx="406" cy="520" r="20" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="594" cy="520" r="20" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="410" cy="522" r="8" fill="{K}"/><circle cx="590" cy="522" r="8" fill="{K}"/>
<path d="M430 740 C430 800 462 822 500 858 C538 822 570 800 570 740Z" fill="{H}" {o}/><ellipse cx="500" cy="662" rx="112" ry="72" fill="{L}" {o}/><ellipse cx="456" cy="644" rx="19" ry="25" fill="{K}"/><ellipse cx="544" cy="644" rx="19" ry="25" fill="{K}"/><path d="M448 702 Q500 724 552 702" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>
{arc('MARSHALL','t',88,540,18)}{arc('MARATHON','b',88,560,18)}
<path d="M58 566 A446 446 0 0 1 94 330" fill="none" stroke="#ffd9a8" stroke-width="20" stroke-linecap="round"/>{star(880,214,46)}{star(118,826,34)}''',1000,1000,'west-virginia-medal.png')
