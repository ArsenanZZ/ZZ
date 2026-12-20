(() => {
  const script = document.currentScript;
  const embedded = script.hasAttribute('data-journal') && window.parent !== window;
  const hostOrigin = new URL(script.src).origin;

  document.documentElement.classList.add('zz-tools-pending');

  function mount() {
    const bars = Array.from(document.querySelectorAll('nav.copy-tools, nav.cn-copy-tools, nav.tools'))
      .filter(bar => bar.matches('.copy-tools, .cn-copy-tools') || bar.querySelector('#copy, #copy-wechat'));
    if (!bars.length || document.querySelector('.zz-article-tools')) return;

    const tools = document.createElement('details');
    tools.className = 'zz-article-tools' + (embedded ? ' is-embedded' : '');
    const summary = document.createElement('summary');
    summary.textContent = '文章工具';
    const panel = document.createElement('div');
    panel.className = 'zz-article-tools-panel';
    tools.append(summary, panel);
    document.body.prepend(tools);
    for (const bar of bars) panel.append(bar);
    const theme = document.querySelector('.article-theme-toggle');
    if (theme && !panel.contains(theme)) panel.prepend(theme);

    function notify(focusTrigger = false) {
      if (embedded) parent.postMessage({kind: 'zz-tools-state', open: tools.open, focusTrigger}, hostOrigin);
    }
    if (embedded) {
      window.addEventListener('message', event => {
        if (event.source !== parent || event.origin !== hostOrigin || event.data?.kind !== 'zz-tools-set') return;
        tools.open = event.data.open === true;
        if (tools.open) panel.querySelector('a[href],button:not(:disabled),select:not(:disabled)')?.focus({preventScroll:true});
      });
    }
    document.addEventListener('pointerdown', event => {
      if (tools.open && !tools.contains(event.target)) tools.open = false;
    });
    tools.addEventListener('toggle', () => notify());
    document.addEventListener('keydown', event => {
      if (event.key !== 'Escape' || !tools.open) return;
      tools.open = false;
      if (embedded) notify(true);
      else summary.focus({preventScroll:true});
    });
    notify();
  }

  // Older editions create the copy bar from their DOMContentLoaded handler.
  function finish() {
    try { mount(); }
    finally { document.documentElement.classList.remove('zz-tools-pending'); }
  }
  if (document.readyState === 'complete') finish();
  else document.addEventListener('DOMContentLoaded', () => setTimeout(finish, 0), {once:true});
})();
