/*! LXGW WenKai Medium (web subset)
Copyright 2021-2026 LXGW (https://github.com/lxgw/LxgwWenKai), with Reserved Font Name '霞鹜', '霞鶩', '落霞孤鹜', '落霞孤鶩' and 'LXGW'. [ADDITIONAL PERMISSION] The Reserved Font Names '霞鹜', '霞鶩', '落霞孤鹜', '落霞孤鶩' and 'LXGW' may continue to be used in Modified Versions recompiled from the Original Version, without modifications to the font source code; or in Modified Versions subsetted or converted to other formats (e.g., WOFF/WOFF2) solely for web font delivery, provided such Modified Versions are not made available as installable desktop fonts (e.g., on mainstream platforms like Google Fonts, or third-party non-commercial platforms recognized by the author @lxgw; other web font platforms please contact the author @lxgw for confirmation).
Copyright 2020 The Klee Project Authors (https://github.com/fontworks-fonts/Klee)

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
https://openfontlicense.org


-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded, 
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
OTHER DEALINGS IN THE FONT SOFTWARE.

*/

;(() => {
  const documents = {"us": '/journal/reader/map-fda39ffa0b0e.bin', "cn": '/journal/reader/map-18622e9d7709.bin'};
  const ids = {"louisville-marathon": 0, "kentucky-derby-marathon-2021": 1, "cleveland-marathon": 2, "new-york-city-marathon": 3, "san-francisco-marathon": 4, "indianapolis-monumental-marathon": 5, "honolulu-marathon": 6, "atlanta-marathon": 7, "kentucky-derby-marathon-2023": 8, "cincinnati-flying-pig-marathon": 9, "denver-colfax-marathon": 10, "anchorage-marathon": 11, "st-joseph-marathon": 12, "chicago-marathon": 13, "nashville-marathon": 14, "west-virginia-marathon": 15, "san-antonio-marathon": 16, "disney-marathon": 17, "miami-marathon": 18, "north-carolina-oak-island-marathon": 19, "little-rock-marathon": 20, "south-carolina-marathon": 21, "kentucky-derby-marathon": 22, "pittsburgh-marathon": 23, "green-bay-marathon": 24, "hatfield-mccoy-marathon": 25, "michigan-meadows-marathon": 26, "new-hampshire-clarence-demar-marathon": 27, "louisville-marathon-2024": 28, "louisiana-marathon": 29, "blue-ridge-marathon": 30, "kentucky-derby-marathon-2025": 31, "fargo-marathon": 32, "hell-on-gravel-marathon": 33, "mad-marathon": 34, "rocket-city-marathon": 35, "arizona-phoenix-marathon": 36, "delaware-marathon": 37, "minnesota-med-city-marathon": 38, "connecticut-simsbury-marathon": 39, "rhode-island-woonsocket-marathon": 40, "massachusetts-holyoke-marathon": 41, "maine-sanford-marathon": 42, "omaha-marathon": 43, "baltimore-marathon-2026": 44, "atlantic-city-marathon-2026": 45, "steel-tank-story": 46, "three-city-pilgrimage": 47, "xiamen-marathon": 48, "wuhan-wuxi-marathon-notes": 49, "wuhan-marathon-2018": 50, "xian-city-wall-marathon": 51, "lanzhou-marathon": 52, "guiyang-marathon-climb": 53, "haikou-marathon": 54, "wuhan-han-marathon": 55, "dalian-trail": 56, "wuhan-graduation": 57, "harbin-marathon": 58, "west-lake-half-marathon": 59, "shanghai-vertical-marathon": 60, "ningbo-dongqian-lake-marathon": 61, "xiangyang-marathon": 62, "guilin-marathon": 63, "hong-kong-marathon": 64, "liupanshui-marathon": 65, "chuxiong-marathon": 66, "lhasa-half-marathon": 67, "qinghai-xining-marathon": 68, "harbin-marathon-2026": 69, "singapore-sundown-marathon": 70, "bangkok-marathon": 71, "mexico-marathon": 72, "pisa-marathon": 73};
  const labels = {us:['Run50 · U.S. 50 States Map','Run50 · 美国50州地图'],
                  cn:['RunCN · China Marathon Map','RunCN · 中国马拉松地图']};
  async function recover(data) {
    const bytes = data.startsWith('/') ? await (await fetch(data)).arrayBuffer() : Uint8Array.from(atob(data), ch => ch.charCodeAt(0));
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    return new Response(stream).text();
  }
  window.mountFootprintMap = async (container, area='us', lang='zh', onOpen, theme='dark') => {
    if (!container || !Object.hasOwn(documents,area)) return;
    lang = lang === 'zh' ? 'zh' : 'en';
    theme = theme === 'light' ? 'light' : 'dark';
    const frame = document.createElement('iframe');
    frame.title = labels[area][Number(lang === 'zh')];
    frame.dataset.footprintMap = area;
    frame.style.cssText = 'display:block;border:0;width:100%;max-width:100%;height:430px;overflow:hidden';
    frame.scrolling = 'no';
    frame.addEventListener('zz-map-open', ({detail:href}) => {
      const url = new URL(href);
      if (url.origin !== 'https://zhennanzhang.com') return;
      const slug = url.pathname.split('/').pop().replace(/(-(modern-rail|editorial|d-rail))?\.html$/, '');
      const id = Object.hasOwn(ids,slug) ? ids[slug] : undefined;
      if (onOpen) onOpen(href, id);
      else window.open(href, '_blank', 'noopener');
    });
    container.replaceChildren(frame);
    try {
      let doc = await recover(documents[area]);
      if (area === 'cn') {
        const script = await recover('/journal/reader/map-cb86d9e164d9.bin');
        doc = doc.replace('<\/body>', () => '<script>' + script + '<\/script><\/body>');
      }
      // Size paired canvases alike and let each SVG fit its own viewBox.
      const pairStyle = container.closest('.map-pair, .zz-pair') ? `
        #run50-us-map-mini, #runcn-china-map-mini { aspect-ratio: 1722 / 989 }
        html[data-theme] #runcn-china-map-mini { background: #a9d8f0 }
      ` : '';
      const cardStyle = `<style>
        .run-map-card > div:first-child > .eyebrow,
        .run-map-card > div:first-child > h2 + p { display: none }
        .run-map-card > .map-window { margin-top: 8px }
        html[data-map-embed] .run-map-card { min-height: 0 }
        ${pairStyle}
      </style>`;
      doc = doc.replace('</head>', cardStyle + '</head>');
      if (frame.parentNode !== container) return;
      frame.srcdoc = doc.replaceAll('ZZLANG', lang).replaceAll('ZZTHEME', theme).replaceAll('ZZPROGRESS', 'updated');
    } catch {
      const link = document.createElement('a');
      link.textContent = frame.title;
      link.href = window.ZZPaths[lang + '/map/' + area] + '#map-cities';
      if (container.ownerDocument !== document) {
        link.target = '_blank';
        link.rel = 'noopener';
      }
      frame.replaceWith(link);
    }
    return frame;
  };
})();
