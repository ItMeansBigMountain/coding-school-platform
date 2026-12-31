const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const { serveDist } = require('./serve-dist.cjs');

(async () => {
  const { server, baseURL } = await serveDist();
  let browser;
  try {
    browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 800 } });
      const errors = [];
      page.on('pageerror', error => errors.push(error.message));
      page.on('response', response => { if (!response.ok()) errors.push(`${response.status()} ${response.url()}`); });
      assert.equal((await page.goto(baseURL)).status(), 200);
      await page.getByRole('heading', { level: 1, name: 'Learn to code by solving problems.' }).waitFor({ timeout: 5000 });
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      assert.equal(await page.locator('script').count(), 0, 'Homepage should not require a JS bundle');
      await page.keyboard.press('Tab');
      await page.getByRole('link', { name: 'Skip to content' }).evaluate(link => {
        if (link !== document.activeElement) throw new Error('Skip link not focused');
      });
      const faq = page.getByText('Where is my sample work saved?', { exact: true });
      await faq.focus();
      await page.keyboard.press('Enter');
      await page.getByText('The demo saves work in this browser', { exact: false }).waitFor();
      const demo = page.getByRole('link', { name: 'Try the sample lesson' });
      await demo.focus();
      await page.keyboard.press('Enter');
      await page.waitForURL('**/classroom.html');
      await page.getByText('Learn by building').waitFor();
      await page.getByRole('link', { name: 'Back to school website' }).click();
      await page.getByRole('heading', { level: 1 }).waitFor();
      assert.deepEqual(errors, []);
      await page.close();
      console.log(`School site: ${width}px PASS (layout, keyboard, FAQ, classroom and return)`);
    }
  } finally {
    await browser?.close();
    server.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
