"""Cartoon drawing of the 2023 Nashville marathon medal: a black neon billboard with a boot, a guitar and a pointing arrow."""
from cartoon_medal import K,save,star,tx
R,B,Y='#ff3b47','#35c4f2','#ffd23f'
bulbs=''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{Y}"/>' for x,y in[(892,250+i*42) for i in range(8)]+[(860-i*42,558) for i in range(5)])
save(f'''<path d="M330 130 V34 H670 V130" fill="none" stroke="{K}" stroke-width="60" stroke-linejoin="round"/><path d="M330 130 V34 H670 V130" fill="none" stroke="#aebccb" stroke-width="28" stroke-linejoin="round"/>
<rect x="24" y="110" width="952" height="770" rx="60" fill="#2a2f52" stroke="{K}" stroke-width="22"/><rect x="58" y="144" width="884" height="702" rx="38" fill="none" stroke="{B}" stroke-width="14"/>
<path d="M128 170 L150 226 L210 230 L163 268 L179 326 L128 293 L77 326 L93 268 L46 230 L106 226Z" fill="{Y}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>
{tx('NASHVILLE',478,430,170,700,28)}
{tx('10.28.23',640,250,72,330,18,Y)}
<path d="M866 220 H918 V584 H700 V622 L600 558 L700 494 V532 H866Z" fill="{R}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>{bulbs}
{tx('MARATHON',446,560,72,290,18,B)}
<path d="M112 470 Q180 500 262 470 L268 640 Q300 700 392 716 Q424 726 420 770 H252 L240 752 L214 752 V788 H136 V700 Q150 600 112 470Z" fill="{R}" stroke="{K}" stroke-width="14" stroke-linejoin="round"/><path d="M150 516 Q188 560 226 516 M160 570 Q190 612 224 570" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M136 756 H214 M252 744 H416" stroke="#fff" stroke-width="10" stroke-linecap="round"/>
<path d="M560 846 C540 740 610 676 690 700 C730 712 750 712 780 694 C850 654 930 720 924 846Z" fill="#ffb347" stroke="{K}" stroke-width="14" stroke-linejoin="round"/><circle cx="738" cy="800" r="46" fill="{K}"/><path d="M738 846 V700" stroke="#fff" stroke-width="10"/>
<path d="M480 790 V690 L540 674 V772" fill="none" stroke="{K}" stroke-width="28" stroke-linejoin="round"/><path d="M480 790 V690 L540 674 V772" fill="none" stroke="{Y}" stroke-width="12" stroke-linejoin="round"/><ellipse cx="464" cy="792" rx="24" ry="18" fill="{Y}" stroke="{K}" stroke-width="10"/><ellipse cx="524" cy="774" rx="24" ry="18" fill="{Y}" stroke="{K}" stroke-width="10"/>
{star(944,150,44)}{star(60,856,34)}''',1000,900,'nashville-medal.png')
