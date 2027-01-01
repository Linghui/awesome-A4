const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = process.argv[2] || path.resolve(__dirname, '..');
const read = rel => fs.readFileSync(path.join(root, rel), 'utf8');
const origin = 'https://linghui.github.io';
const home = origin + '/awesome-A4/';
// Optional second path points at the complete Pages artifact before preview rendering.
const staged = process.argv[3];
const site = staged || path.join(root, 'docs');
const published = rel => fs.readFileSync(path.join(site, rel), 'utf8');
const script = published('a4-analytics.js');
const tracker = published('index.html').match(/src="(a4-analytics\.js\?v=\d+)"/)[1];
const files = new Map();
const detailed = (lang, work) => [{kind: 'download', lang, work}];
const registry = read('scripts/stage_partial_gallery_locales.py')
  .split(/^PARTIAL = \{$/m)[1]?.split(/^\}$/m)[0];
const locales = Array.from(registry?.matchAll(/^\s*"([a-z0-9-]+)":/gm) || [], m => m[1]);
assert.ok(locales.length >= 8, 'Use the full supplemental gallery locale registry');

function mock(locationHref, locale, privacy={}, documentLang='en') {
  let events = [];
  const handlers = {};
  const location = new URL(locationHref);
  const document = {
    getElementById: id => id === 'locale' && locale ? {value: locale} : null,
    documentElement: {lang: documentLang},
    visibilityState: 'visible',
    readyState: 'complete',
    addEventListener: (type, listener) => {handlers[type] = listener;},
  };
  vm.runInNewContext(script, {
    URL, location, document, window: privacy.window || {},
    navigator: privacy.navigator || {},
    fetch: (_, opts) => {
      assert.equal(opts.credentials, 'omit');
      assert.equal(opts.referrerPolicy, 'no-referrer');
      events.push(JSON.parse(opts.body));
      return Promise.resolve();
    },
  });
  const fire = (href, type='click', button=0, disabled=false) => {
    events.length = 0;
    handlers[type]?.({type, button, target: {closest: () => ({
      href, getAttribute: () => disabled ? 'true' : null,
    })}});
    return events.slice();
  };
  return {events, fire};
}

const gallery = mock(home, 'fr');
assert.deepEqual(gallery.events, [{kind:'page',lang:'fr'}]);
for (const item of JSON.parse(published('catalog.json')).items) {
  for (const [lang, edition] of Object.entries(item.editions)) {
    const expected = detailed(lang, item.id);
    assert.deepEqual(gallery.fire(edition.pdf), expected, edition.pdf);
    files.set(new URL(edition.pdf, home).href, expected);
  }
}
let count = 0;
for (const locale of locales) {
  const page = 'language-pilots/' + locale + '/';
  const links = [...published(page + 'index.html').matchAll(/href="(assets\/[^"]+\.pdf)"/g)]
    .map(m => m[1]);
  assert.ok(links.length, 'No PDF targets for ' + locale);
  const directory = mock(home + page);
  for (const href of links) {
    // Static fallback, unified gallery card, and unified gallery preview share this target.
    const id=href.slice('assets/'.length,-'.pdf'.length);
    files.set(new URL(page + href, home).href, detailed(locale, id));
    assert.deepEqual(directory.fire(href), detailed(locale,id), page + href);
    assert.deepEqual(gallery.fire(page + href), detailed(locale,id), page + href);
    count++;
  }
}
// A working gallery handler alone is insufficient: the static pages need it too.
let pages = 0, clicks = 0;
function verifyPages(dir = '') {
  for (const entry of fs.readdirSync(path.join(site, dir), {withFileTypes:true})) {
    const rel = dir + entry.name;
    if (entry.isDirectory()) {
      if (rel !== 'printables') verifyPages(rel + '/');
      continue;
    }
    if (!rel.endsWith('.html')) continue;
    const html = published(rel);
    const links = Array.from(html.matchAll(/<a\b[^>]*?\bhref=["']([^"']+\.pdf(?:[?#][^"']*)?)["']/gi),
      m => new URL(m[1], home + rel)).filter(url => url.origin === origin);
    if (rel !== 'index.html' && !links.length) continue;
    const scripts = Array.from(html.matchAll(/<script\b[^>]*?\bsrc=["']([^"']*a4-analytics\.js[^"']*)["']/gi),
      m => new URL(m[1], home + rel).href);
    assert.equal(scripts.length, 1, 'Expected one tracker on ' + rel);
    // Legacy source pages have their tracker versions aligned by stage_download_analytics.
    // The new isiZulu source must already reference the current tracker; the shipped
    // site must match it on every PDF-bearing page.
    if (staged || rel === 'language-pilots/zu/index.html') {
      assert.equal(scripts[0], home + tracker, 'Stale tracker on ' + rel);
    }
    pages++;
    for (const url of links) {
      const canonical = url.origin + url.pathname;
      if (staged) assert.ok(files.has(canonical), 'Unmapped PDF on ' + rel + ': ' + url.pathname);
      const sent = gallery.fire(url.href);
      assert.ok(sent.length === 1 && sent[0].work && sent[0].lang !== 'unknown', rel + ': ' + url.pathname);
      if (files.has(canonical)) assert.deepEqual(sent, files.get(canonical), rel + ': ' + url.pathname);
      clicks++;
    }
  }
}
verifyPages();
// Zulu: actual preview/download paths and attribution for direct and regional tags.
const zuPage=home+'language-pilots/zu/';
const zuIds=['family-paper-symbol-bingo','paper-reading-reflection-cards','fold-a-reading-line-guide'];
const zuDirectory=mock(zuPage, undefined, {}, 'zu-Latn');
assert.deepEqual(zuDirectory.events,[{kind:'page',lang:'zu'}]);
assert.deepEqual(mock(home,'zu').events,[{kind:'page',lang:'zu'}]);
assert.deepEqual(mock(home,'zu-Latn').events,[{kind:'page',lang:'zu'}]);
assert.deepEqual(mock(home,'zz').events,[{kind:'page',lang:'unknown'}]);
for(const id of zuIds) {
  const href='assets/'+id+'.pdf';
  const full='language-pilots/zu/'+href;
  assert.deepEqual(zuDirectory.fire(href), detailed('zu',id));
  assert.deepEqual(mock(home,'fr').fire(full), detailed('zu',id));
  assert.deepEqual(mock(home,'zu').fire(full+'?private=1#x'), detailed('zu',id));
  assert.deepEqual(mock(home,'zu').fire(full.replace('/zu/','/zz/')),[]);
  assert.deepEqual(mock(home,'zu').fire(full.replace(/\.pdf$/,'_invalid.pdf')),[]);
  assert.deepEqual(mock(home,'zu').fire('https://example.org/awesome-A4/'+full),[]);
  for(const privacy of [{navigator:{globalPrivacyControl:true}},{navigator:{doNotTrack:'1'}},{window:{doNotTrack:'1'}}]) {
    const blocked=mock(zuPage,undefined,privacy,'zu-Latn');
    assert.deepEqual(blocked.events,[]);
    assert.deepEqual(blocked.fire(href),[]);
  }
}
const first = 'language-pilots/ta/assets/family-paper-symbol-bingo.pdf';
const m = mock(home, 'ta');
assert.deepEqual(m.fire(first,'auxclick',1),detailed('ta','family-paper-symbol-bingo'));
assert.deepEqual(m.fire(first,'auxclick',2),[]);
assert.deepEqual(m.fire(first,'click',0,true),[]);
assert.deepEqual(m.fire(first.replace('/ta/','/zz/')),[]);
assert.deepEqual(m.fire(first.replace('family-paper','family_paper')),[]);
assert.deepEqual(m.fire('https://example.com/awesome-A4/'+first),[]);
assert.deepEqual(m.fire('printables/02-games-and-cards/x/editions/en/printable.pdf'),detailed('en','x'));
assert.deepEqual(m.fire('printables/02-games-and-cards/weekly-logic-pack-2026-W50/editions/pt/printable.pdf?source=private#fragment'),detailed('pt','weekly-logic-pack-2026-W50'));
assert.deepEqual(m.fire('printables/01-paper-crafts/tangram-puzzle-pack-2026-W50/editions/universal/printable.pdf'),detailed('universal','tangram-puzzle-pack-2026-W50'));
assert.deepEqual(m.fire('printables/01-paper-crafts/accordion-pocket-paper-fan/editions/zh/preview.png'),[]);
assert.deepEqual(m.fire('printables/01-paper-crafts/tangram-puzzle-pack-2026-W50/printable.pdf'),detailed('universal','tangram-puzzle-pack-2026-W50'));
assert.deepEqual(m.fire('printables/unknown/printable.pdf'),[]);
assert.deepEqual(m.fire('printables/02-games-and-cards/x/editions/xx/printable.pdf'),[]);
assert.deepEqual(m.fire('http://['),[]);
assert.deepEqual(mock('https://example.org/awesome-A4/').fire(first),[]);
assert.deepEqual(mock(origin+'/other/').fire(home+first),[]);
for (const p of [{navigator:{doNotTrack:'1'}},{window:{doNotTrack:'1'}},{navigator:{globalPrivacyControl:true}}]) {
  const blocked = mock(home,'ta', p);
  assert.deepEqual(blocked.events,[]);
  assert.deepEqual(blocked.fire(first),[]);
}
console.log('Passed:', files.size, 'catalogue editions including', count, 'supplemental PDFs,', pages,
  'pages,', clicks, 'static links and privacy controls. No outbound requests.');
