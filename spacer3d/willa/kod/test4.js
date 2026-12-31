// mysz: przeciagniecie od strzalki obraca, zwykle klikniecie przechodzi; ograniczony ruch
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const rm of ['no-preference', 'reduce']) {
    const c = await b.newContext({ viewport: { width: 1000, height: 620 }, reducedMotion: rm }), p = await c.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); const st = () => p.evaluate(() => SPACER.stan());
    await p.goto('http://127.0.0.1:8791/index.html#salon'); await p.waitForFunction(() => window.SPACER && SPACER.stan().foto >= 1, null, { timeout: 30000 }); const r = await p.locator('.strz').nth(0).boundingBox(), x = r.x + r.width / 2, y = r.y + r.height / 2;
    await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.move(x - 60, y); await p.mouse.move(x - 160, y + 5); await p.mouse.up(); await p.waitForTimeout(1500); const a = await st(); await p.locator('.strz').nth(0).click(); await p.waitForFunction(() => SPACER.stan().teraz === 'b21' && !SPACER.stan().ruch, null, { timeout: 20000 });
    await p.goBack().catch(() => {}); console.log(rm, 'po przeciagnieciu', a.teraz, a.yaw.toFixed(1), 'klik ->', 'b21 ok', er.join('|') || 'bez bledow'); await c.close();
  }
  await b.close();
})();
