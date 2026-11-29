// browser_evaluate ile enjekte et (place sayfasi açıkken). Detay çeker.
// Döner: {name, rating, addr, phone, site}
() => {
  const q = s => document.querySelector(s);
  const ab = q('button[data-item-id="address"]');
  const pb = q('button[data-item-id^="phone:tel:"]');
  const se = q('a[data-item-id="authority"]');
  const rt = q('div.F7nice span[aria-hidden="true"]');
  return JSON.stringify({
    name: (q('h1') || {}).textContent || null,
    rating: rt ? rt.textContent.trim() : null,
    addr: ab ? ab.getAttribute('aria-label') : null,
    phone: pb ? pb.getAttribute('data-item-id').replace('phone:tel:', '') : null,
    site: se ? se.href : null
  });
}
