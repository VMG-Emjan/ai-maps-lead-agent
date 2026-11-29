// browser_evaluate ile enjekte et (site iletişim sayfası açıkken).
// Cloudflare maskeli e-postaları da DOM'dan yakalar.
// Döner: {mailtos:[...], found:[...]}
() => {
  const mails = (document.body.innerHTML.match(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g) || []);
  const mailtos = [...document.querySelectorAll('a[href^="mailto:"]')].map(a => a.href.replace('mailto:', ''));
  return JSON.stringify({
    mailtos: [...new Set(mailtos)],
    found: [...new Set(mails)].slice(0, 10)
  });
}
