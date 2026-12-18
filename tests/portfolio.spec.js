const { test, expect } = require('@playwright/test');
const pages = ['index.html', 'projects.html', 'profile.html', 'case-rtk.html', 'case-epc.html', 'case-cost.html'];
const languages = { en: ['en', 'ltr'], zh: ['zh-Hans', 'ltr'], fa: ['fa', 'rtl'] };

for (const width of [320, 375, 1440]) {
  for (const [language, [lang, dir]] of Object.entries(languages)) {
    test(`${width}px / ${language}: all pages and navigation`, async ({ page, request }) => {
      await page.setViewportSize({ width, height: 900 });
      await page.goto('/index.html');
      await page.locator('#language').selectOption(language);
      for (const path of pages) {
        await page.goto('/' + path);
        await expect(page.locator('html')).toHaveAttribute('lang', lang);
        await expect(page.locator('html')).toHaveAttribute('dir', dir);
        await expect(page.locator('#language')).toHaveValue(language);
        await expect(page.locator('h1')).toBeVisible();
        await expect(page.locator('.navlinks a')).toHaveCount(4);
        for (const link of await page.locator('.navlinks a').all()) await expect(link).toBeVisible();
        const result = await page.evaluate(() => {
          const words = portfolioWords;
          const missing = [...document.querySelectorAll('[data-i18n], [data-i18n-label], [data-i18n-content], [data-i18n-title]')]
            .flatMap(el => ['i18n', 'i18nLabel', 'i18nContent', 'i18nTitle'].filter(k => el.dataset[k])
              .filter(k => !words[el.dataset[k]] || ['en', 'zh', 'fa'].some(l => !words[el.dataset[k]][l])));
          const untranslated = [...document.querySelectorAll('[data-i18n]')]
            .filter(el => el.textContent !== words[el.dataset.i18n][document.getElementById('language').value])
            .map(el => el.dataset.i18n);
          const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
          const unkeyed = [];
          while (walker.nextNode()) {
            const node = walker.currentNode;
            const parent = node.parentElement;
            if (!node.textContent.trim() || parent.closest('[data-i18n], select, bdi')) continue;
            if (node.textContent.trim() === '©') continue;
            unkeyed.push(node.textContent.trim());
          }
          return {
            missing, untranslated, unkeyed,
            brokenImages: [...document.images].filter(img => img.complete && !img.naturalWidth).map(img => img.src),
            overflow: document.documentElement.scrollWidth > innerWidth,
            links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
            canonical: document.querySelector('link[rel=canonical]')?.href,
            description: document.querySelector('meta[name=description]')?.content,
          };
        });
        expect(result.missing).toEqual([]);
        expect(result.untranslated).toEqual([]);
        expect(result.unkeyed).toEqual([]);
        expect(result.brokenImages).toEqual([]);
        expect(result.overflow).toBe(false);
        expect(result.canonical).toContain('webberoo-prog.github.io/moses-ai-engineering-lab/');
        expect(result.description).toBeTruthy();
        for (const href of result.links.filter(h => !/^(https?:|mailto:|#)/.test(h))) {
          expect((await request.get('/' + href)).ok(), href).toBeTruthy();
        }
      }
      await page.reload();
      await expect(page.locator('html')).toHaveAttribute('dir', dir);
      await expect(page.locator('#language')).toHaveValue(language);
    });
  }
}

test('switch languages and isolate technical text', async ({ page }) => {
  await page.goto('/case-rtk.html');
  await page.locator('#language').selectOption('fa');
  await expect(page.locator('h1 bdi[dir=ltr]')).toHaveCount(1);
  await expect(page.locator('footer bdi[dir=ltr]').filter({ hasText: 'webberoo@gmail.com' })).toBeVisible();
  await page.locator('#language').selectOption('zh');
  await expect(page.locator('h1')).toContainText('测量');
  await page.locator('#language').selectOption('en');
  await expect(page.locator('h1')).toContainText('Surveying');
});
