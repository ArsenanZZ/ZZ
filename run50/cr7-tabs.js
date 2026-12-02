/* CR7 editions use the script library's existing banner, dashboard and recording rows. */
(() => {
  const root = document.querySelector('.main-content');
  const welcome = document.getElementById('welcome');
  const picker = document.getElementById('scriptSelect');
  const openExisting = window.switchScript;
  const entries = new Map(window.run50CR7.map(entry => [entry.id, entry]));
  const et = new Map((window.run50VoiceEditions?.find(e => e.id === 'et')?.scripts || []).map(s => [s.id, s]));
  const routes = new Map();
  const cardDefaults = new Map();
  const editionLabel = 'CR7';
  // Other editions can add their own navigation when first opened.
  new MutationObserver(changes => {
    for (const change of changes) for (const panel of change.addedNodes) {
      const tab = panel.querySelector?.('.cr7-nav [data-edition="cr7"]');
      if (tab && tab.textContent !== editionLabel) tab.textContent = editionLabel;
    }
  }).observe(root,{childList:true});
  const preferred = new URL(location.href).searchParams.get('agent') || document.documentElement.dataset.defaultEdition;
  const el = (tag, cls, value) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (value) node.textContent = value;
    return node;
  };
  const css = el('style');
  css.textContent = `
    .cr7-nav {display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end;margin:0 0 12px}
    .header-banner.cr7-actions {display:flow-root;padding-top:12px}
    .cr7-nav>a,.cr7-nav>button {position:static!important;display:inline-flex;align-items:center;justify-content:center;
      margin:0;min-height:29px;box-sizing:border-box;padding:5px 10px;border:0;border-radius:6px;
      font-family:inherit;font-size:13px;font-weight:700;line-height:1.4;color:white;background:rgba(255,255,255,.2);text-decoration:none;white-space:nowrap;cursor:pointer}
    .cr7-nav>a[data-edition] {color:#182638;background:#f2f4f8}
    .cr7-nav>a[aria-current="page"] {background:#ffe2aa;color:#292219;box-shadow:inset 0 -2px 0 #c37b19}
    .cr7-nav>a:focus-visible,.cr7-nav>button:focus-visible {outline:3px solid white;outline-offset:2px}
    .cr7-record .cue-tag {white-space:normal}
    .cr7-record .footer a {color:inherit;margin:.2em .6em;display:inline-block}
    @media(max-width:600px){.cr7-nav {gap:6px}.cr7-nav>a,.cr7-nav>button{min-height:33px}}
  `;
  document.head.append(css);

  function mark(text, parent) {
    text.split('**').forEach((chunk,i) => parent.append(i % 2 ? el('span','highlight',chunk) : document.createTextNode(chunk)));
  }
  function headerTabs(header, race, current) {
    if (!header || header.querySelector('.cr7-nav')) return;
    const existing = header.querySelector('.et-header-actions');
    const nav = existing || el('nav');
    const english = header.querySelector('a[href*="english-practice"]');
    const back = header.querySelector('button') || el('button','','← 返回');
    if (!back.onclick) back.onclick = () => window.jumpToYear(race.year);
    nav.replaceChildren();
    nav.classList.add('cr7-nav');
    nav.setAttribute('aria-label','本场口播版本与导航');
    for (const [key, id] of Object.entries(race.versions)) {
      const label = {original:'阿森男原稿',et:'E.T.中文口播',cr7:editionLabel}[key];
      const tab = el('a','',label);
      tab.href = '#' + id;
      tab.dataset.edition = key;
      if (key === current) tab.setAttribute('aria-current','page');
      tab.addEventListener('click',event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        if (location.hash !== '#' + id) history.pushState(null,'','#' + id);
        open(race,key);
        document.getElementById(id)?.querySelector('.cr7-nav [aria-current]')?.focus({preventScroll:true});
      });
      nav.append(tab);
    }
    if (english) nav.append(english);
    nav.append(back);
    header.classList.add('cr7-actions');
    if (!existing) header.prepend(nav);
  }

  function createPanel(race, edition) {
    const script = edition === 'cr7' ? entries.get(race.key) : et.get(race.key);
    const template = race.original || document.getElementById(race.id + '-et');
    const panel = el('article', (template?.className || 'container theme-nh').replace(/\bactive\b/g,'') + ' cr7-record');
    if (template) panel.style.cssText = template.style.cssText;
    panel.id = race.versions[edition];
    panel.lang = 'zh-CN';
    const header = el('div','header-banner');
    const series = race.key.endsWith('.html') || /^script-(?:cn-|hk$)/.test(race.key) ? 'RunCN'
      : ['script-mx','script-it'].includes(race.key) ? 'RunWorld' : 'Run50';
    header.append(el('div','header-tag',series + ' 挑战计划'),
      el('h1','',race.place + '｜' + script.title),
      el('div','header-subtitle','博主：阿森男　|　' + race.event));
    const english = template?.querySelector('a[href*="english-practice"]');
    if (english) header.append(english.cloneNode(true));
    headerTabs(header,race,edition);
    panel.append(header);
    const originalDash = template?.querySelector('.dashboard-section');
    if (originalDash) {
      const dashboard = originalDash.cloneNode(true);
      dashboard.querySelector('[data-map-slot]')?.replaceChildren();
      dashboard.querySelectorAll('[id]').forEach(n => n.removeAttribute('id'));
      panel.append(dashboard);
      if (typeof _SC_STATE !== 'undefined' && _SC_STATE[template.id]) _SC_STATE[panel.id] = _SC_STATE[template.id];
    } else {
      const dash = el('div','dashboard-section'), table = el('div','stats-table');
      for (const [name,val] of [['站点',race.place],['城市',race.city],['年份',race.year]]) {
        const cell = el('div','stats-cell');
        cell.append(el('div','stats-val',val),el('div','stats-title',name));
        table.append(cell);
      }
      dash.append(table); panel.append(dash);
    }
    const body = el('div','content-body');
    if (script.guide) {
      const guide = el('div','info-callout');
      const duration = script.durationLabel ? '　预计口播 ' + script.durationLabel + '。' : '';
      guide.append(el('strong','','💡 创作者录制指南：'),document.createTextNode(' ' + script.guide + duration));
      body.append(guide);
    }
    let block;
    script.sections.forEach(([cue,copy],i) => {
      if (i % 3 === 0) { block = el('div','section-block'); body.append(block); }
      const line = el('div','script-row'), spoken = el('div','script-text');
      mark(copy,spoken);
      line.append(el('div','cue-tag',cue),spoken); block.append(line);
    });
    const footer = el('div','footer');
    for (const [name,url] of script.sources || []) {
      const a = el('a','',name); a.href = url; a.target = '_blank'; a.rel = 'noopener'; footer.append(a);
    }
    panel.append(body,footer); root.append(panel);
    return panel;
  }
  function open(race, edition) {
    const id = race.versions[edition];
    if (!document.getElementById(id)) createPanel(race,edition);
    openExisting(id);
    picker.value = race.id;
    window.scrollTo({top:0,behavior:'instant'});
  }
  function registerCard(card) {
    const cardTarget = card.getAttribute('onclick')?.match(/switchScript\('([^']+)'\)/)?.[1];
    const key = cardTarget?.replace(/--g4$/, '') || card.dataset.storyFile;
    if (!entries.has(key)) return;
    const id = key.endsWith('.html') ? 'script-cn-' + key.slice(0,-5) : key;
    const value = cls => card.querySelector('.' + cls)?.textContent.trim() || '';
    const original = document.getElementById(id);
    const etNative = document.getElementById(id + '-et');
    const versions = {cr7:id + '--cr7'};
    if (original) versions.original = id;
    if (etNative || et.has(key)) versions.et = etNative?.id || id + '--et';
    const race = {key,id,original,versions,year:value('rc-date').slice(0,4),place:value('rc-state'),city:value('rc-city'),event:value('rc-race')};
    if (original && !root.contains(original)) root.append(original);
    headerTabs(original?.querySelector('.header-banner'),race,'original');
    headerTabs(etNative?.querySelector('.header-banner'),race,'et');
    const defaultVersion = versions[preferred] ? preferred : 'cr7';
    cardDefaults.set(id,{race,edition:defaultVersion});
    for (const [edition, target] of Object.entries(versions)) routes.set(target,{race,edition});
    if (!original) routes.set(id,{race,edition:defaultVersion});
    // Native card and selector entries use the race ID, while header links name an exact edition.
    card.addEventListener('click',event => {
      if (event.target.closest('a,button')) return;
      event.stopImmediatePropagation();
      open(race, defaultVersion);
    }, true);
    if (!original) {
      card.classList.remove('placeholder');
      const badge = card.querySelector('.rc-soon');
      if (badge) {
        const a = el('a','rc-soon','CR7');
        a.href = '#' + versions.cr7;
        a.dataset.en = 'CR7';
        a.addEventListener('click',event => {
          event.stopPropagation();
          if (!event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) { event.preventDefault(); open(race,'cr7'); }
        });
        if (cardTarget?.endsWith('--g4')) {
          const other = el('a',badge.className,badge.textContent);
          other.href = '#' + cardTarget;
          other.dataset.en = badge.dataset.en || badge.textContent;
          other.addEventListener('click',event => {
            event.stopPropagation();
            if (!event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
              event.preventDefault();
              window.switchScript(cardTarget);
            }
          });
          badge.replaceWith(a,document.createTextNode(' '),other);
        } else {
          badge.replaceWith(a);
        }
      }
      if (![...picker.options].some(o => o.value === id)) picker.add(new Option(race.year + ' · ' + race.city + ' · ' + race.event,id));
    }
  }
  welcome.querySelectorAll('.race-card').forEach(registerCard);
  // Editions may append a new season's race cards after the initial timeline has loaded.
  const grid = welcome.querySelector('.race-grid');
  if (grid) new MutationObserver(changes => {
    let added = false;
    for (const change of changes) for (const node of change.addedNodes) {
      if (node.matches?.('.race-card')) { registerCard(node); added = true; }
    }
    if (added && routes.has(location.hash.slice(1))) restore();
  }).observe(grid,{childList:true});
  picker.onchange = () => {
    const target = cardDefaults.get(picker.value);
    if (target) open(target.race,target.edition);
    else window.switchScript(picker.value);
  };
  window.switchScript = id => {
    if (id === 'welcome') { window.showWelcome(); history.replaceState(null,'','#welcome'); return; }
    const route = routes.get(id);
    if (route) open(route.race,route.edition);
    else openExisting(id);
  };
  function restore() {
    const id = location.hash.slice(1);
    if (routes.has(id)) window.switchScript(id);
    else if (!id || id === 'welcome') window.showWelcome();
  }
  window.addEventListener('hashchange',restore);
  restore();
})();
