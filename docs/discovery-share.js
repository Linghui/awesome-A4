(() => {
  'use strict';
  const button = document.querySelector('.discovery-share');
  if (!button) return;
  const field = document.querySelector('.discovery-copy input');
  const url = document.querySelector('link[rel=canonical]').href;
  button.hidden = false;
  field.addEventListener('focus', () => field.select());
  button.addEventListener('click', async () => {
    if (navigator.share) {
      try { await navigator.share({title: document.querySelector('h1').textContent, url}); return; }
      catch (error) { if (error.name === 'AbortError') return; }
    }
    if (navigator.clipboard?.writeText) {
      try {
        await navigator.clipboard.writeText(url);
        document.querySelector('#share-status').textContent = button.dataset.confirm;
        return;
      } catch { /* regular selectable URL remains available */ }
    }
    field.closest('details').open = true;
    field.focus();
    field.select();
  });
})();
