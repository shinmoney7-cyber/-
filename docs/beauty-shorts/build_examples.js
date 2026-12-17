// 장면 시안 이미지(examples/)를 studio.html의 그리기 코드로 다시 만든다.
// 장면별 실사 사진은 build_mobile.py의 SCENE_PHOTOS를 그대로 쓴다.
//
//     NODE_PATH=$(npm root -g) node docs/beauty-shorts/build_examples.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const os = require('os');

const HERE = __dirname, REF = path.join(HERE, 'photos', 'reference'), OUT = path.join(HERE, 'examples');
const py = fs.readFileSync(path.join(HERE, 'build_mobile.py'), 'utf8');
const block = py.slice(py.indexOf('SCENE_PHOTOS = {'), py.indexOf('}', py.indexOf('SCENE_PHOTOS = {')));
const MAP = {};
for (const [, v, i, f] of block.matchAll(/"([A-Z])-(\d+)": "([^"]+)"/g)) (MAP[v] = MAP[v] || {})[i] = f;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'bs-ex-')), page = path.join(tmp, 'page.html');
  fs.writeFileSync(page, '<!doctype html><html><head><meta charset="utf-8"></head><body>' + fs.readFileSync(path.join(HERE, 'studio.html'), 'utf8') + '</body></html>');
  const px = process.env.HTTPS_PROXY || process.env.https_proxy; // 웹폰트(구글 폰트)를 받으려면 프록시를 거친다
  const b = await chromium.launch(px ? { proxy: { server: px } } : {});
  const p = await (await b.newContext({ viewport: { width: 1280, height: 900 }, ignoreHTTPSErrors: true })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + page, { waitUntil: 'domcontentloaded' });
  await p.waitForFunction(() => window.BS && window.BS.ready, null, { timeout: 60000 });
  const save = async (expr, name) => { const d = await p.evaluate(expr); fs.writeFileSync(path.join(OUT, name), Buffer.from(d.split(',')[1], 'base64')); };
  for (const v of ['A', 'B', 'C', 'D', 'E', 'F', 'H', 'L', 'I']) {
    await p.click('#tab-' + v); await p.waitForTimeout(200);
    for (const [i, f] of Object.entries(MAP[v] || {})) await p.setInputFiles(`#ph-${v}-${i}`, path.join(REF, f));
    await p.waitForTimeout(300);
    { // 기본 얼굴: 이 버전에서 가장 많이 쓴 사진 (사진을 따로 안 넣은 얼굴 장면에 들어감)
      const cnt = {}; for (const f of Object.values(MAP[v] || {})) cnt[f] = (cnt[f] || 0) + 1;
      const top = Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a])[0];
      if (top) await p.evaluate(([v, d]) => new Promise(r => { const im = new Image(); im.onload = () => { BS.PHOTOS['face-' + v] = im; r(); }; im.src = d; }), [v, 'data:image/webp;base64,' + fs.readFileSync(path.join(REF, top)).toString('base64')]);
    }
    await p.waitForTimeout(500);
    for (const i of Object.keys(MAP[v] || {})) await save(`BS.sceneCanvas('${v}',${i},{clean:true}).toDataURL('image/jpeg',0.9)`, `photo_${v}${+i + 1}.jpg`);
    const n = await p.evaluate(`BS.VERSIONS['${v}'].scenes.length`);
    for (let i = 0; i < n; i++) await save(`(()=>{const s=BS.sceneCanvas('${v}',${i},{clean:true});const c=document.createElement('canvas');c.width=432;c.height=768;c.getContext('2d').drawImage(s,0,0,432,768);return c.toDataURL('image/jpeg',0.82)})()`, `frames/${v}${i + 1}.jpg`);
    await save(`BS.boardCanvas('${v}').toDataURL('image/jpeg',0.88)`, `storyboard_${v}_photo.jpg`);
  }
  await b.close(); fs.rmSync(tmp, { recursive: true, force: true });
  if (errs.length) { console.error(errs); process.exit(1); }
  console.log('examples: A~F, H, L, I');
})();
