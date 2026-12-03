(() => {
  const scripts = window.run50VoiceEditions?.find(edition => edition.id === 'et')?.scripts;
  if (!scripts) return;
  const maps = {"script-az":["https://zhennanzhang.com/assets/arizona-map-textured-20261102.png","Run50 美国地图，巨人柱指引与星标定位亚利桑那巴克艾"],"script-de":["https://zhennanzhang.com/assets/delaware-review-20261103/map.png","Run50 美国地图，星标定位特拉华威尔明顿"],"script-mn":["https://zhennanzhang.com/assets/minnesota-editorial-20261013/map-minnesota.jpg","Run50 美国地图，罗切斯特城市地标指向明尼苏达星标"],"script-mm-ct":["https://zhennanzhang.com/assets/connecticut-editorial/map.jpg?v=oak-hand-2","第32州康涅狄格，星标辛斯伯里"],"script-mm-ri":["https://zhennanzhang.com/assets/rhode-island-editorial/map.jpg?v=nautical-arrow-2","第33州罗得岛，星标文索基特"],"script-mm-ma":["https://zhennanzhang.com/assets/massachusetts-editorial/map.jpg?v=paper-quill-1","第34州马萨诸塞，星标霍利奥克"],"script-mm-me":["https://zhennanzhang.com/assets/maine-editorial/map.jpg?v=pine-pointer-2","第35州缅因，星标桑福德"],"script-la":["https://zhennanzhang.com/assets/wechat-run50-map-louisiana-23-editorial.jpg?v=crawfish-pointer-1","第23州路易斯安那，星标巴吞鲁日"],"script-va":["https://zhennanzhang.com/assets/wechat-blue-ridge-marathon-map-callout-20261008.png","Run50 弗吉尼亚地图"],"script-ky-50":["https://zhennanzhang.com/assets/wechat-kentucky-derby-marathon-2025-map-callout-20261008.png","Run50 肯塔基地图"],"script-nd":["https://zhennanzhang.com/assets/wechat-fargo-marathon-map-callout-20261008.png","Run50 北达科他地图"],"script-ks":["https://zhennanzhang.com/assets/wechat-hell-on-gravel-marathon-map-callout-20261008.png","Run50 堪萨斯地图"],"script-vt":["https://zhennanzhang.com/assets/wechat-mad-marathon-map-callout-20261008.png","Run50 佛蒙特地图"],"script-mx":["https://zhennanzhang.com/assets/cn-article-maps/world-light-50623a7d888a36d0.png","RunWorld 本站地图"],"script-cn-xy":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/xiangyang-marathon.jpg","RunCN 第24站历史地图，累计至襄阳"],"script-cn-gl":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/guilin-marathon.jpg","RunCN 第25站历史地图，累计至桂林"],"script-hk":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/hong-kong-marathon.jpg","RunCN 第26站历史地图，累计至香港"],"script-al":["https://zhennanzhang.com/assets/wechat-rocket-city-map-clear-20261108.png","Run50 阿拉巴马地图"],"script-it":["https://zhennanzhang.com/assets/cn-article-maps/world-light-f01a19b3ccef91fc.png","RunWorld 本站地图"],"script-fl-d-run":["https://zhennanzhang.com/assets/cn-article-maps/us-light-76d725058a78c755.png","Run50 本站地图"],"script-fl-disney":["https://zhennanzhang.com/assets/cn-article-maps/us-light-76d725058a78c755.png","Run50 本站地图"],"script-ky-2020":["https://zhennanzhang.com/assets/run50-first-five-20261102/kentucky-map.png","Run50 本站地图"],"script-ky-d2021":["https://zhennanzhang.com/assets/run50-first-five-20261102/kentucky-map.png","Run50 本站地图"],"script-oh-cle":["https://zhennanzhang.com/assets/run50-first-five-20261102/cleveland-map.png","Run50 本站地图"],"script-ny":["https://zhennanzhang.com/assets/run50-first-five-20261102/new-york-map.png","Run50 美国地图，自由女神像指向纽约市星标，点亮第3州"],"script-ca":["https://zhennanzhang.com/assets/run50-first-five-20261102/san-francisco-map.png","Run50 美国地图，金门大桥指向旧金山星标，点亮第4州"],"script-in":["https://zhennanzhang.com/assets/cn-article-maps/us-light-ce3eb6da6c8ee740.png","Run50 本站地图"],"script-hi-hon":["https://zhennanzhang.com/assets/cn-article-maps/us-light-e875ceb18f289aba.png","Run50 本站地图"],"script-ga":["https://zhennanzhang.com/assets/cn-article-maps/us-light-c436d11a43679037.png","Run50 本站地图"],"script-ky-d2022":["https://zhennanzhang.com/assets/cn-article-maps/us-light-322942d44d981f33.png","Run50 本站地图"],"script-ky-d2023":["https://zhennanzhang.com/assets/cn-article-maps/us-light-322942d44d981f33.png","Run50 本站地图"],"script-oh-pig":["https://zhennanzhang.com/assets/cn-article-maps/us-light-f4521cf392f02f61.png","Run50 本站地图"],"script-co":["https://zhennanzhang.com/assets/cn-article-maps/us-light-90c87d48b72b3b65.png","Run50 本站地图"],"script-ak":["https://zhennanzhang.com/assets/cn-article-maps/us-light-2301e39639a702fa.png","Run50 本站地图"],"script-mo":["https://zhennanzhang.com/assets/cn-article-maps/us-light-4249f417d72bbe80.png","Run50 本站地图"],"script-il":["https://zhennanzhang.com/assets/cn-article-maps/us-light-0ad1addda4e021cd.png","Run50 本站地图"],"script-tn":["https://zhennanzhang.com/assets/cn-article-maps/us-light-70a414f028dada34.png","Run50 本站地图"],"script-wv":["https://zhennanzhang.com/assets/cn-article-maps/us-light-13bafcb74f826810.png","Run50 本站地图"],"script-tx-sa":["https://zhennanzhang.com/assets/cn-article-maps/us-light-1433acce02564b68.png","Run50 本站地图"],"script-ne":["https://zhennanzhang.com/assets/omaha-2026/map-corn-20261006.jpg","Run50第36州，内布拉斯加；星标奥马哈"],"script-md":["https://zhennanzhang.com/assets/run50-baltimore-2026/map.jpg","截至第37州马里兰的 Run50 足迹，未点亮新泽西"],"script-nj":["https://zhennanzhang.com/assets/run50-atlantic-city-2026/map.jpg","截至第38州新泽西的 Run50 足迹"],"script-pa":["https://zhennanzhang.com/assets/pittsburgh-wechat-maps/pa-light.png","Run50 本站地图"],"script-ky-derby":["https://zhennanzhang.com/assets/cn-article-maps/us-light-322942d44d981f33.png","Run50 本站地图"],"script-ky-grad":["https://zhennanzhang.com/assets/wechat-run50-map-louisville-2024-editorial.jpg","肯塔基第1州番外，星标路易斯维尔"],"script-nh":["https://zhennanzhang.com/assets/wechat-run50-map-new-hampshire-22-editorial.jpg","Run50 第22州，新罕布什尔地图"],"script-mi":["https://zhennanzhang.com/assets/wechat-run50-map-michigan-21-editorial.jpg","密歇根手绘地图，星标大急流城"],"script-ky":["https://zhennanzhang.com/assets/cn-article-maps/us-light-hatfield-south-williamson-20260917.png","Run50 本站地图"],"script-wi":["https://zhennanzhang.com/assets/cn-article-maps/us-light-52b684ccaf1dbdcb.png","Run50 本站地图"],"script-fl":["https://zhennanzhang.com/assets/cn-article-maps/us-light-76d725058a78c755.png","Run50 本站地图"],"script-nc":["https://zhennanzhang.com/assets/cn-article-maps/us-light-86bd40d8b3ccbc39.png","Run50 本站地图"],"script-ar":["https://zhennanzhang.com/assets/cn-article-maps/us-light-57b86bbfd42a0046.png","Run50 本站地图"],"script-sc":["https://zhennanzhang.com/assets/cn-article-maps/us-light-e54b43ad85bebd22.png","Run50 本站地图"],"steel-tank-story.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/steel-tank-story.jpg","RunCN 第1—6站历史地图，累计至哈尔滨"],"three-city-pilgrimage.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/three-city-pilgrimage.jpg","RunCN 第7—9站历史地图，累计至长沙"],"xiamen-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/xiamen-marathon.jpg","RunCN 第10站历史地图，累计至厦门"],"wuhan-wuxi-marathon-notes.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/wuhan-wuxi-marathon-notes.jpg","RunCN 第11站历史地图，累计至无锡"],"wuhan-marathon-2018.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/wuhan-marathon-2018.jpg","RunCN 第12站历史地图，累计至武汉"],"xian-city-wall-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/xian-city-wall-marathon.jpg","RunCN 第13站历史地图，累计至西安"],"lanzhou-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/lanzhou-marathon.jpg","RunCN 第14站历史地图，累计至兰州"],"guiyang-marathon-climb.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/guiyang-marathon-climb.jpg","RunCN 第15站历史地图，累计至贵阳"],"haikou-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/haikou-marathon.jpg","RunCN 第16站历史地图，累计至海口"],"wuhan-han-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/wuhan-han-marathon.jpg","RunCN 第17站历史地图，累计至武汉"],"dalian-trail.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/dalian-trail.jpg","RunCN 第18站历史地图，累计至大连"],"wuhan-graduation.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/wuhan-graduation.jpg","RunCN 第19站历史地图，累计至北京"],"harbin-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/harbin-marathon.jpg","RunCN 第20站历史地图，累计至哈尔滨"],"west-lake-half-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/west-lake-half-marathon.jpg","RunCN 第21站历史地图，累计至杭州"],"shanghai-vertical-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/shanghai-vertical-marathon.jpg","RunCN 第22站历史地图，累计至上海"],"ningbo-dongqian-lake-marathon.html":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/ningbo-dongqian-lake-marathon.jpg","RunCN 第23站历史地图，累计至宁波"],"script-cn-lps":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/liupanshui-marathon.jpg","RunCN 第27站历史地图，累计至六盘水"],"script-cn-cx":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/chuxiong-marathon.jpg","RunCN 第28站历史地图，累计至楚雄"],"script-cn-lhasa":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/lhasa-half-marathon.jpg","RunCN 中国地图，藏戏面具与星标定位西藏拉萨"],"script-cn-xn":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/qinghai-xining-marathon.jpg","RunCN 第30站历史地图，累计至西宁"],"script-cn-hrb26":["https://zhennanzhang.com/assets/runcn-article-maps-20261022/harbin-marathon-2026.jpg?v=20261024-north-callout","RunCN 第31站历史足迹，定位黑龙江哈尔滨"]};
  const byRoute = new Map();
  const byStory = new Map();
  const cards = new Map();
  for (const script of scripts) {
    const route = script.id.endsWith('.html') ? 'script-cn-' + script.id.slice(0, -5) : script.id;
    byRoute.set(route, script);
    if (script.id.endsWith('.html')) byStory.set(script.id, script);
  }
  function enhancePanel(panel) {
    if (!panel?.id || !/-{1,2}et$/.test(panel.id)) return;
    const route = panel.id.replace(/-{1,2}et$/, '');
    const script = byRoute.get(route);
    if (!script) return;
    const dashboard = panel.querySelector('.dashboard-section');
    const card = cards.get(route);
    if (dashboard && card && !dashboard.querySelector('.map-section') && maps[script.id]) {
      const map = document.createElement('div');
      map.className = 'map-section et-journal-map';
      dashboard.prepend(map);
      if (script.id==='script-ky-d2022' && typeof _SC_STATE!=='undefined' && typeof _injectMap==='function') {
        _SC_STATE[panel.id]={s:'KY'};
        map.dataset.mapSlot='true';
        _injectMap(panel.id);
      } else {
        const img = document.createElement('img');
        [img.src,img.alt]=maps[script.id];
        img.loading='lazy';
        img.decoding='async';
        map.append(img);
      }
      const number=card.querySelector('.rc-num')?.textContent.trim();
      if (number) {
        const progress=document.createElement('div');
        progress.className='progress-container';
        const label=document.createElement('div'); label.className='progress-label';
        const series=panel.querySelector('.header-tag')?.textContent.trim() || '';
        label.textContent=series+' · 本场编号 '+number;
        progress.append(label);map.after(progress);
      }
      const stats=dashboard.querySelector('.stats-table');
      if(stats && stats.children.length===3){
        const fields=[['.rc-state','地区'],['.rc-city','城市'],['.rc-date','日期'],['.rc-race','赛事']];
        const cells=fields.map(([selector,title])=>{
          const cell=document.createElement('div'),value=document.createElement('div'),label=document.createElement('div');
          cell.className='stats-cell';value.className='stats-val';label.className='stats-title';value.textContent=card.querySelector(selector)?.textContent.trim();label.textContent=title;
          cell.append(value,label);return cell;
        });
        stats.replaceChildren(...cells);
      }
    }
    const nav = panel.querySelector('.header-banner .cr7-nav, .header-banner .et-header-actions');
    if (!script || !nav || nav.querySelector('a[href*="english-practice"]')) return;
    const practice = document.createElement('a');
    practice.textContent = '🎧 英文跟读';
    practice.href = 'et-english-practice.html?race=' + encodeURIComponent(script.id);
    nav.insertBefore(practice, nav.querySelector('button'));
  }
  function addEntries() {
    const welcome = document.getElementById('welcome');
    if (!welcome) return;
    for (const card of welcome.querySelectorAll('.race-card')) {
      const clickRoute = card.getAttribute('onclick')?.match(/switchScript\('([^']+)'\)/)?.[1]?.replace(/--(?:g4|cr7|claude|et)$/,'');
      const script = byRoute.get(clickRoute) || byStory.get(card.dataset.storyFile);
      if (!script) continue;
      const route = script.id.endsWith('.html') ? 'script-cn-' + script.id.slice(0,-5) : script.id;
      cards.set(route,card);
      const target = document.getElementById(route+'-et') ? route+'-et' : route+'--et';
      if (card.querySelector('a[href="#'+target+'"]')) continue;
      const link = document.createElement('a');
      link.className = 'et-voice-entry';
      link.textContent = 'E.T.中文口播';
      link.href = '#' + target;
      link.addEventListener('click', event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        event.stopPropagation();
        if (location.hash !== link.hash) history.pushState(null, '', link.hash);
        window.switchScript(target);
      });
      card.append(link);
    }
    document.querySelectorAll('.container[id$="-et"]').forEach(enhancePanel);
  }
  const style = document.createElement('style');
  style.textContent = '.race-card .et-voice-entry{display:inline-block;margin:5px 4px 0;padding:3px 8px;font-size:0.78rem;font-weight:650;border-radius:4px;color:var(--text,#223245);background:var(--card-bg,#edf2f6);text-underline-offset:2px}.et-voice-entry:focus-visible{outline:2px solid currentColor;outline-offset:2px}';
  style.textContent+='.et-journal-map img{display:block;margin:auto;width:auto;max-width:100%;height:auto;max-height:390px;object-fit:contain}.cr7-record[id$="-et"] .stats-val{overflow-wrap:anywhere}';
  document.head.append(style);
  addEntries();
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addEntries, {once:true});
  const root = document.querySelector('.main-content');
  if (root) new MutationObserver(records => {
    for (const record of records) for (const node of record.addedNodes) {
      if (node.nodeType === 1 && node.matches('.container[id$="-et"]')) enhancePanel(node);
    }
  }).observe(root, {childList:true});
})();
