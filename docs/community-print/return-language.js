(() => {
  // Preserve only a known gallery language, never a supplied destination.
  const source = new URLSearchParams(location.search).getAll('from');
  const returnLocales = new Set(['ne', 'ha', 'am', 'bn', 'ur', 'ta', 'te', 'jv', 'mr', 'gu', 'kn', 'hi', 'as', 'mai', 'th', 'km', 'si', 'vi', 'uk', 'or', 'ml']);
  if (source.length !== 1 || !returnLocales.has(source[0])) return;
  const gallery = new URL('../../', location.href);
  gallery.searchParams.set('lang', source[0]);
  for (const link of document.querySelectorAll('[data-pilot-return]')) link.href = gallery.href;
})();
