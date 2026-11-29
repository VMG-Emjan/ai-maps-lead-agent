// browser_evaluate ile enjekte et. Arama feed'inden tüm ajans kartlarını çeker.
// Döner: [{name, rating, site, link}]. site reklam (aclk) ise gerçek değildir, ele.
() => {
  const out = [];
  document.querySelectorAll('div[role="feed"] > div').forEach(c => {
    const a = c.querySelector('a.hfpxzc'); if (!a) return;
    const rt = c.querySelector('span.MW4etd');
    const wb = c.querySelector('a[data-value="Web Sitesi"]');
    let site = wb ? wb.href : null;
    if (site && site.includes('/aclk?')) site = null; // reklam linki = gerçek site değil
    out.push({
      name: a.getAttribute('aria-label'),
      rating: rt ? rt.textContent.trim() : null,
      site,
      link: a.href
    });
  });
  return JSON.stringify(out);
}
