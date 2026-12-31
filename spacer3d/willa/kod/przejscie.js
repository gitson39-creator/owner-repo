// klatki przejscia: przejscie.js wyjscie slug nr_strzalki
const { chromium } = require('playwright');
(async () => {
  const [o, s, n] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 760, height: 480 } }); const er = []; p.on('pageerror', e => er.push(e.message));
  await p.addInitScript(() => { let T = 0, q = []; window.__skok = d => { T += d; const f = q; q = []; f.forEach(c => c(T)); }; window.requestAnimationFrame = c => (q.push(c), 1); performance.now = () => T; });
  await p.goto(`http://127.0.0.1:8790/index.html#${s}`); for (let i = 0; i < 60; i++) { await p.waitForTimeout(100); const g = await p.evaluate(() => { __skok(40); return SPACER.stan().foto; }); if (g >= 1) break; }
  await p.waitForTimeout(1500); await p.evaluate(i => document.querySelectorAll('.strz')[i].click(), +n); let k = 0;
  for (let i = 0; i < 80 && k < 9; i++) { const st = await p.evaluate(() => { __skok(60); return SPACER.stan(); }); if (st.ruch === 'idz' || k) { if (i % 2 === 0 || st.ruch !== 'idz') await p.screenshot({ path: `${o}_${k++}.png` }); } else await p.waitForTimeout(30); }
  console.log(o, k, JSON.stringify(await p.evaluate(() => SPACER.stan())), er.join('|')); await b.close();
})();
