#!/usr/bin/env node
/* מייצר את הקבצים שהקליניקה צריכה כדי להציג את תרשימי הטיפול והמצבים של כתר בתוך כרטיס המטופל:
   clinic-charts.json  כל התרשימים המונפשים (ציור כף הרגל, המבטים מהצדדים, השלבים, ההערות)
   clinic-kb.json      המצבים של כתר (כולל איזה תרשים שייך לכל מצב) והשלבים הכתובים של כל תרשים, לבניית תוכנית הטיפול
   המקור: keter-data.js (שנוצר ב־make-keter-data.py). אחרי כל שינוי בתרשימים או במצבים בכתר:
     node make-clinic-kb.js
   ואז מעלים לארטיפקט "הקליניקה" את clinic-charts.json, clinic-kb.json ואת img/charts/foot_*.webp אם השתנו. */
const fs = require('fs'), path = require('path');
const here = __dirname;
const src = fs.readFileSync(path.join(here, 'keter-data.js'), 'utf8');
const K = new Function(src + '\n;return K;')();
const strip = h => String(h || '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
const steps = st => [...String(st || '').matchAll(/<li>([\s\S]*?)<\/li>/g)].map(m => strip(m[1]));

const charts = {};
for (const [k, c] of Object.entries(K.charts)) {
  if (!c.tf) continue;
  charts[k] = {t: c.t, inn: c.inn || '', g: c.g || '', tf: c.tf, tv: c.tv || null, intro: c.intro || '', st: c.st || '', note: c.note || {}, cap: c.cap || '', loc: !!c.loc};
}
const kb = {
  v: new Date().toISOString().slice(0, 10),
  charts: Object.entries(charts).map(([k, c]) => ({k, t: c.t, g: c.g, inn: c.inn, loc: c.loc, intro: strip(c.intro), steps: steps(c.st), note: c.note})),
  conds: K.conds.map(c => ({n: c.n, g: c.g, sys: c.sys, ch: (c.ch || []).filter(k => charts[k]), sym: c.sym || '', phys: c.phys || '', emo: c.emo || '',
    foot: (c.foot || []).map(f => ({n: f.n, t: f.t, s: f.s || []})), x: c.x || null})),
  alias: K.condAlias || {}
};
fs.writeFileSync(path.join(here, 'clinic-charts.json'), JSON.stringify(charts));
fs.writeFileSync(path.join(here, 'clinic-kb.json'), JSON.stringify(kb));
console.log('charts', Object.keys(charts).length, 'conds', kb.conds.length, 'with charts', kb.conds.filter(c => c.ch.length).length);
