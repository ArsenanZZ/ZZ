/* Copy the plain-white Delaware article to the WeChat editor, whole or in parts. */
(() => {
  'use strict';
  const article = document.getElementById('a');
  const button = document.getElementById('copy-wechat');
  const scope = document.getElementById('copy-scope');
  const mode = document.getElementById('copy-images');
  const status = document.getElementById('copy-status');
  const themeButtons = [...document.querySelectorAll('[data-theme-choice]')];
  const site = 'https://zhennanzhang.com';

  function setTheme(theme) {
    document.documentElement.dataset.theme = theme;
    article.querySelectorAll('[data-light-src]').forEach(el =>
      el.setAttribute(el.tagName === 'SOURCE' ? 'srcset' : 'src', el.getAttribute('data-' + theme + '-src')));
    themeButtons.forEach(el => el.setAttribute('aria-pressed', String(el.dataset.themeChoice === theme)));
  }
  // White by default; readers can switch to the dark version in the tools menu.
  themeButtons.forEach(el => el.addEventListener('click', () => setTheme(el.dataset.themeChoice)));
  setTheme('light');

  // Always copies the light version: WeChat recolours it for dark mode itself.
  async function build() {
    const wrapper = document.createElement('section');
    wrapper.style.cssText = article.firstElementChild.style.cssText;
    for (const node of article.firstElementChild.children) {
      if (scope.value === 'all' || node.dataset.part === scope.value) wrapper.append(node.cloneNode(true));
    }
    wrapper.querySelectorAll('picture').forEach(el => el.replaceWith(el.querySelector('img')));
    const images = [...wrapper.querySelectorAll('img')];
    for (const img of images) {
      const path = img.getAttribute('data-light-src') || img.getAttribute('src');
      for (const name of ['data-light-src', 'data-dark-src', 'loading', 'decoding', 'width', 'height', 'fetchpriority']) img.removeAttribute(name);
      img.setAttribute('src', new URL(path, site).href);
      img.dataset.path = path;
    }
    wrapper.querySelectorAll('[data-part]').forEach(el => el.removeAttribute('data-part'));
    if (mode.value === 'embedded') {
      let next = 0, done = 0;
      await Promise.all(Array.from({length: 4}, async () => {
        while (next < images.length) {
          const img = images[next++];
          const response = await fetch(img.dataset.path);
          if (!response.ok) throw new Error('Image unavailable');
          const blob = await response.blob();
          img.setAttribute('src', await new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = () => resolve(reader.result);
            reader.onerror = reject;
            reader.readAsDataURL(blob);
          }));
          status.textContent = `正在准备图片 ${++done}/${images.length}…`;
        }
      }));
    }
    images.forEach(img => img.removeAttribute('data-path'));
    return wrapper;
  }

  function copySelection(html, text) {
    const holder = document.createElement('div');
    holder.style.cssText = 'position:fixed;left:-10000px;top:0';
    holder.textContent = '复制';
    document.body.append(holder);
    const write = event => {
      event.clipboardData.setData('text/html', html);
      event.clipboardData.setData('text/plain', text);
      event.preventDefault();
    };
    document.addEventListener('copy', write);
    try {
      getSelection().selectAllChildren(holder);
      if (!document.execCommand('copy')) throw new Error('Copy unavailable');
    } finally {
      document.removeEventListener('copy', write);
      getSelection().removeAllRanges();
      holder.remove();
    }
  }

  button.addEventListener('click', async () => {
    const controls = [button, scope, mode];
    controls.forEach(el => { el.disabled = true; });
    status.textContent = '正在复制…';
    try {
      const content = await build();
      const html = content.outerHTML, text = content.innerText || content.textContent;
      try {
        await navigator.clipboard.write([new ClipboardItem({
          'text/html': new Blob([html], {type: 'text/html'}),
          'text/plain': new Blob([text], {type: 'text/plain'})
        })]);
      } catch (_) { copySelection(html, text); }
      const size = new Blob([html]).size / 1048576;
      status.textContent = `${scope.value === 'all' ? '全文' : '本段'}已复制（${size.toFixed(1)} MB）` + (size >= 10 ? '，太大可能贴不进公众号，建议分段复制' : '');
    } catch (_) {
      status.textContent = '复制未成功，请允许剪贴板权限后重试';
    } finally { controls.forEach(el => { el.disabled = false; }); }
  });
})();
