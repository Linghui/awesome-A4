const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = process.argv[2] || path.resolve(__dirname, '..');
const read = rel => fs.readFileSync(path.join(root, rel), 'utf8');
const origin = 'https://linghui.github.io';
const home = origin + '/awesome-A4/';
const script = read('docs/a4-analytics.js');
const registry = read('scripts/stage_partial_gallery_locales.py')
  .split(/^PARTIAL = \{$/m)[1]?.split(/^\}$/m)[0];
const locales = Array.from(registry?.matchAll(/^\s*"([a-z0-9-]+)":/gm) || [], m => m[1]);
assert.ok(locales.length >= 8, 'Use the full supplemental gallery locale registry');

function mock(locationHref, locale, privacy={}) {
  let events = [];
  const handlers = {};
  const location = new URL(locationHref);
  const document = {
    getElementById: id => id === 'locale' && locale ? {value: locale} : null,
    documentElement: {lang: 'en'},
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

const detailed=(lang,work)=>[{kind:"download",lang,work}];
let count = 0;
for (const locale of locales) {
  const page = 'language-pilots/' + locale + '/';
  const links = [...read('docs/' + page + 'index.html').matchAll(/href="(assets\/[^"]+\.pdf)"/g)]
    .map(m => m[1]);
  assert.ok(links.length, 'No PDF targets for ' + locale);
  for (const href of links) {
    // Static fallback, unified gallery card, and unified gallery preview share this target.
    const id=href.slice('assets/'.length,-'.pdf'.length);
    assert.deepEqual(mock(home + page).fire(href), detailed(locale,id), page + href);
    assert.deepEqual(mock(home, locale).fire(page + href), detailed(locale,id), page + href);
    count++;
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
for (const p of [{navigator:{doNotTrack:'1'}},{window:{doNotTrack:'1'}},{navigator:{globalPrivacyControl:true}}]) {
  const blocked = mock(home,'ta', p);
  assert.deepEqual(blocked.events,[]);
  assert.deepEqual(blocked.fire(first),[]);
}
console.log('Passed: '+count+' real supplemental PDF links, baseline controls, local privacy mock; no outbound requests.');
