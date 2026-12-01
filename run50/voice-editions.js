/* Each edition supplies an id, a display name and scripts keyed to timeline races. */
(() => {
  const main = document.querySelector('.main-content');
  const welcome = document.getElementById('welcome');
  const picker = document.getElementById('scriptSelect');
  const editions = window.run50VoiceEditions || [];
  const names = new Map([['original', '阿森男原稿'], ...editions.map(e => [e.id, e.name])]);
  const races = new Map();
  const panels = new Map();
  const oldOpen = window.switchScript;
  const oldHome = window.showWelcome;
  const english = () => document.documentElement.dataset.lang === 'en';
  const el = (tag, cls, text) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  };
  const textOf = (card, cls) => card.querySelector('.' + cls)?.textContent.trim() || '';
  const data = new Map(editions.map(e => [e.id, new Map(e.scripts.map(s => [s.id, s]))]));

  for (const card of welcome.querySelectorAll('.race-card')) {
    const key = card.getAttribute('onclick')?.match(/switchScript\('([^']+)'\)/)?.[1] || card.dataset.storyFile;
    if (!key) continue;
    const id = key.endsWith('.html') ? 'script-cn-' + key.slice(0, -5) : key;
    const versions = new Map();
    const original = document.getElementById(id);
    if (original?.querySelector('.script-text')) {
      if (!main.contains(original)) main.append(original);
      versions.set('original', { panel: original, id });
    }
    for (const [edition, scripts] of data) {
      if (scripts.has(key)) versions.set(edition, { script: scripts.get(key), id: id + '--' + edition });
    }
    if (!versions.size) continue;
    const year = textOf(card, 'rc-date').slice(0, 4);
    const caption = [year, textOf(card, 'rc-city'), textOf(card, 'rc-race')].join(' · ');
    const race = { key, id, year, caption, versions, card };
    for (const [edition, version] of versions) panels.set(version.id, { race, edition });
    races.set(id, race);
    card.dataset.voiceRace = id;
    card.classList.remove('placeholder');
    card.querySelector('.rc-soon')?.remove();
    const link = el('a', 'voice-card-link');
    card.append(link);
    race.link = link;
    card.onclick = event => {
      if (event.target.closest('a,button,select')) return;
      openRace(id);
    };
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      openRace(id);
    });
  }

  const filterBar = el('div', 'voice-toolbar');
  const filterLabel = el('label', '', '口播版本');
  const filter = el('select');
  filter.id = filterLabel.htmlFor = 'voice-edition-filter';
  filter.add(new Option('全部版本', 'all'));
  for (const [key, name] of names) {
    if ([...races.values()].some(r => r.versions.has(key))) filter.add(new Option(name, key));
  }
  const count = el('span', 'voice-count');
  count.setAttribute('aria-live', 'polite');
  filterBar.append(filterLabel, filter, count);
  welcome.querySelector('.welcome-header').after(filterBar);
  const requested = new URL(location.href).searchParams.get('agent') || document.documentElement.dataset.defaultEdition;
  filter.value = [...filter.options].some(o => o.value === requested) ? requested : 'all';

  function selectedEdition(race) {
    return race.versions.has(filter.value) ? filter.value : race.versions.keys().next().value;
  }
  function saveFilter() {
    if (location.protocol === 'file:') return;
    const url = new URL(location.href);
    if (filter.value === 'all') url.searchParams.delete('agent');
    else url.searchParams.set('agent', filter.value);
    history.replaceState(null, '', url);
  }
  function updateList() {
    const activeId = main.querySelector('.container.active')?.id;
    picker.replaceChildren(new Option(english() ? 'Choose a voiceover' : '选择赛事口播', 'welcome'));
    picker.setAttribute('aria-label', '选择赛事口播');
    const years = new Set();
    let visible = 0;
    for (const race of races.values()) {
      const show = filter.value === 'all' || race.versions.has(filter.value);
      race.card.hidden = !show;
      if (!show) continue;
      visible++;
      years.add(race.year);
      const version = race.versions.get(selectedEdition(race));
      race.link.href = '#' + version.id;
      race.link.textContent = filter.value === 'all' ? [...race.versions.keys()].map(v => names.get(v)).join(' / ') : names.get(filter.value);
      const title = [race.year, textOf(race.card, 'rc-city'), textOf(race.card, 'rc-race')].join(' · ');
      picker.add(new Option(title, race.id));
    }
    for (const node of welcome.querySelectorAll('.year-divider')) node.hidden = !years.has(node.textContent.trim());
    for (const node of document.querySelectorAll('.rail a[href^="#year-"]')) node.hidden = !years.has(node.hash.slice(6));
    picker.value = panels.get(activeId)?.race.id || 'welcome';
    count.textContent = visible + ' 场';
  }
  filter.onchange = () => { saveFilter(); updateList(); };

  function render(race, edition) {
    const version = race.versions.get(edition);
    if (!version.panel) {
      const panel = el('article', 'container voice-edition-panel');
      panel.id = version.id;
      panel.lang = 'zh-CN';
      const head = el('header', 'voice-story-head');
      head.append(el('p', '', race.caption), el('h1', '', version.script.title));
      const body = el('div', 'voice-manuscript');
      for (const [cue, copy] of version.script.sections) {
        const section = el('section');
        section.append(el('h2', '', cue), el('p', '', copy));
        body.append(section);
      }
      const sources = el('details');
      sources.append(el('summary', '', '跑记与史料'));
      for (const [label, url] of version.script.sources) {
        const source = el('a', '', label);
        source.href = url;
        source.target = '_blank';
        source.rel = 'noopener';
        sources.append(source);
      }
      body.append(sources);
      panel.append(head, body);
      main.append(panel);
      version.panel = panel;
    }
    if (!version.panel.querySelector('.voice-toolbar')) {
      const bar = el('div', 'voice-toolbar');
      const label = el('label', '', '本场口播');
      const choice = el('select');
      choice.id = label.htmlFor = 'edition-' + version.id;
      for (const key of race.versions.keys()) choice.add(new Option(names.get(key), key));
      choice.value = edition;
      choice.onchange = () => {
        const next = choice.value;
        choice.value = edition;
        if (filter.value !== 'all') { filter.value = next; saveFilter(); updateList(); }
        openRace(race.id, next);
      };
      const back = el('button', '', '返回赛事列表');
      back.type = 'button';
      back.onclick = () => window.showWelcome();
      bar.append(label, choice, back);
      version.panel.prepend(bar);
    }
    return version;
  }
  function openRace(id, edition) {
    const race = races.get(id);
    if (!race) return;
    const chosen = edition || selectedEdition(race);
    if (filter.value !== 'all' && filter.value !== chosen) {
      filter.value = chosen;
      saveFilter();
      updateList();
    }
    const version = render(race, chosen);
    oldOpen(version.id);
    window.scrollTo({ top: 0, behavior: 'instant' });
    picker.value = race.id;
  }
  window.switchScript = id => {
    if (id === 'welcome') return window.showWelcome();
    if (races.has(id)) return openRace(id);
    const target = panels.get(id);
    if (target) return openRace(target.race.id, target.edition);
    return oldOpen(id);
  };
  window.showWelcome = () => {
    oldHome();
    history.replaceState(null, '', '#welcome');
    window.scrollTo({ top: 0 });
  };
  function restore() {
    const id = location.hash.slice(1);
    if (races.has(id) || panels.has(id)) window.switchScript(id);
    else if (id === 'welcome' || !id) oldHome();
    else if (/^year-\d{4}$/.test(id)) window.jumpToYear(id.slice(5));
  }
  updateList();
  restore();
  window.addEventListener('hashchange', restore);
  new MutationObserver(updateList).observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });
})();
