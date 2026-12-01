// node tools/stills.mjs <t> [t …] → out/stills/t_<t>.jpg (single frames, same capture as the render)
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const LIB = process.env.LIB || 'C:/Users/HP/lemo-opuscar';
const { openDemo, closeServer } = await import(pathToFileURL(path.join(LIB, 'core/render/page.mjs')).href);
const DEMO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'); const out = path.join(DEMO, 'out', 'stills'); fs.mkdirSync(out, { recursive: true });
const { browser, page } = await openDemo(DEMO, {});
const msgs = []; page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') msgs.push(m.text()); }); page.on('pageerror', e => msgs.push('PAGEERROR ' + e.message));
for (const a of process.argv.slice(2)) { const t = +a; await page.evaluate(t => window.render(t), t);
  fs.writeFileSync(path.join(out, `t_${a}.jpg`), await page.screenshot({ type: 'jpeg', quality: 85 })); }
console.log('stills', process.argv.length - 2, msgs.slice(0, 12).join('\n')); await browser.close(); closeServer(); process.exit(0);
