// klika kazde przejscie z zadanych miejsc i sprawdza cel; test2.js od do
const { chromium } = require('playwright');
(async () => {
  const [a, z, sz, wy] = process.argv.slice(2).map(Number), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: sz, height: wy } }); const er = []; p.on('pageerror', e => er.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') er.push(m.text().slice(0, 250)); });
  await p.goto('http://127.0.0.1:8791/ramka'); const f = p.frames()[1]; await f.waitForFunction(() => window.SPACER && SPACER.stan().foto >= 1, null, { timeout: 30000 });
  const M = await f.evaluate(() => MIEJSCA.map(m => ({ id: m.id, l: m.l.map(x => x.d) }))); let ok = 0, zle = [];
  const czekaj = id => f.waitForFunction(i => { const s = SPACER.stan(); return s.teraz === i && !s.ruch && s.pelne; }, id, { timeout: 20000 });
  for (const m of M.slice(a, z)) for (let i = 0; i < m.l.length; i++) {
    try { if ((await f.evaluate(() => SPACER.stan().teraz)) !== m.id) { await f.click(`#lista button[data-id=${m.id}]`); await czekaj(m.id); } await f.locator('.strz').nth(i).click({ timeout: 8000 }); await czekaj(m.l[i]); ok++; } catch (e) { zle.push(m.id + '>' + m.l[i] + ' ' + e.message.split('\n').slice(0, 1) + ' ' + JSON.stringify(await f.evaluate(() => SPACER.stan()))); await p.waitForTimeout(500); }
  }
  console.log(a, z, 'przejscia ok', ok, 'zle', zle.length, zle.slice(0, 5).join('\n'), er.length ? 'BLEDY ' + [...new Set(er)].slice(0, 4).join(' | ') : 'bez bledow'); await b.close();
})();
