(() => {
  const model = document.querySelector('.evaluation-model');
  if (!model) return;

  function reveal(hash) {
    if (!hash) return null;
    let id;
    try {
      id = decodeURIComponent(hash.slice(1));
    } catch {
      return null;
    }
    const target = document.getElementById(id);
    if (!model.contains(target)) return null;

    // Event permalinks point to the article, not a child of the disclosure.
    // Reveal only that article's Results and evidence, not sibling events.
    let opened = false;
    const eventResults = target.matches('article.evaluation-event')
      ? target.querySelector(':scope > details.evaluation-event-data') : null;
    for (let details = eventResults || target.closest('details'); details;
      details = details.parentElement?.closest('details')) {
      if (!details.open) {
        details.open = true;
        opened = true;
      }
    }
    return opened ? target : null;
  }

  // Reveal first so the browser can perform normal link navigation, including
  // focus, scrolling, and history. Do not intercept external or modified clicks.
  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey ||
        event.shiftKey || event.altKey) return;
    const link = event.target.closest?.('a[href]');
    if (!link || link.hasAttribute('download') || (link.target && link.target !== '_self')) return;
    const url = new URL(link.href);
    if (url.origin === location.origin && url.pathname === location.pathname &&
        url.search === location.search) reveal(url.hash);
  });

  function revealLocation() {
    reveal(location.hash)?.scrollIntoView();
  }
  window.addEventListener('hashchange', revealLocation);
  revealLocation();
})();
