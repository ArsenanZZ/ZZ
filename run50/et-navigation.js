(() => {
  const scripts = window.run50VoiceEditions?.find(edition => edition.id === 'et')?.scripts;
  if (!scripts) return;
  const byRoute = new Map();
  const byStory = new Map();
  for (const script of scripts) {
    const route = script.id.endsWith('.html') ? 'script-cn-' + script.id.slice(0, -5) : script.id;
    byRoute.set(route, script);
    if (script.id.endsWith('.html')) byStory.set(script.id, script);
  }
  function enhancePanel(panel) {
    if (!panel?.id || !/-{1,2}et$/.test(panel.id)) return;
    const route = panel.id.replace(/-{1,2}et$/, '');
    const script = byRoute.get(route);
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
