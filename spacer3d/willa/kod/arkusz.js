// arkusz.js wyjscie szer wys "slug:yaw:pit:zoom" ...  (bez yaw = widok startowy)
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [o, w, h, ...L] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h } }); const er = []; p.on('pageerror', e => er.push(e.message)); p.on('console', m => { if (m.type() === 'error') er.push(m.text().slice(0, 200)); });
  let i = 0; for (const x of L) { const [s, y, q, z] = x.split(':'); await p.goto(`http://127.0.0.1:8790/index.html?${i}#${s}`, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.SPACER && SPACER.stan().foto >= 1, null, { timeout: 30000 }).catch(() => er.push('czas ' + x)); await p.addStyleTag({ content: '#wskazowka{display:none!important}' }); if (y !== undefined) await p.evaluate(a => SPACER.patrz(...a), [+y, +(q || 0), +(z || 1)]); await p.waitForTimeout(350); await p.screenshot({ path: `${o}_${i++}.png` }); }
  if (er.length) console.log(er.slice(0, 6).join('\n')); await b.close();
})();
