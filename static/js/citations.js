(() => {
  if (!navigator.clipboard?.writeText) return;
  for (const button of document.querySelectorAll('[data-copy-citation]')) {
    const citation = button.closest('.publication-citation');
    const text = citation.querySelector('[data-citation-text]');
    const permalink = citation.querySelector('[data-citation-permalink]');
    const status = citation.querySelector('[data-copy-status]');
    button.hidden = false;
    button.addEventListener('click', async () => {
      status.textContent = '';
      try {
        await navigator.clipboard.writeText(`${text.textContent.trim()} ${permalink.href}`);
        status.textContent = 'Citation copied.';
      } catch {
        status.textContent = 'Could not copy automatically. Select and copy the text above.';
      }
    });
  }
})();
