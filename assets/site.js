(() => {
  'use strict';
  const languages = { en: ['en', 'ltr'], zh: ['zh-Hans', 'ltr'], fa: ['fa', 'rtl'] };
  const storageKey = 'moses-lang';
  const select = document.getElementById('language');
  const technical = /(?<![A-Za-z0-9])(?:RTK|GIS|EPC|BOMs?|PV|AI|KML|GitHub|[0-9]+)(?![A-Za-z0-9])/g;
  function renderText(element, value) {
    const fragment = document.createDocumentFragment();
    let position = 0;
    for (const match of value.matchAll(technical)) {
      fragment.append(document.createTextNode(value.slice(position, match.index)));
      const isolated = document.createElement('bdi');
      isolated.dir = 'ltr';
      isolated.textContent = match[0];
      fragment.append(isolated);
      position = match.index + match[0].length;
    }
    fragment.append(document.createTextNode(value.slice(position)));
    element.replaceChildren(fragment);
  }
  function setLanguage(language) {
    const current = Object.hasOwn(languages, language) ? language : 'en';
    const [lang, dir] = languages[current];
    document.documentElement.lang = lang;
    document.documentElement.dir = dir;
    document.querySelectorAll('[data-i18n]').forEach(element => {
      renderText(element, portfolioWords[element.dataset.i18n][current]);
    });
    document.querySelectorAll('[data-i18n-label]').forEach(element => {
      element.setAttribute('aria-label', portfolioWords[element.dataset.i18nLabel][current]);
    });
    document.querySelectorAll('[data-i18n-content]').forEach(element => {
      element.content = portfolioWords[element.dataset.i18nContent][current];
    });
    document.querySelectorAll('[data-i18n-title]').forEach(element => {
      const key = element.dataset.i18nTitle;
      const title = portfolioWords[key][current] + ' | ' + portfolioWords.brand[current];
      if (element.tagName === 'TITLE') element.textContent = title;
      else element.content = title;
    });
    select.value = current;
    try { localStorage.setItem(storageKey, current); } catch { /* Storage can be unavailable. */ }
  }
  let saved = 'en';
  try { saved = localStorage.getItem(storageKey) || 'en'; } catch { /* Use English. */ }
  setLanguage(saved);
  select.addEventListener('change', () => setLanguage(select.value));
  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.navlinks a').forEach(link => {
    if (link.getAttribute('href') === page) link.setAttribute('aria-current', 'page');
  });
})();
