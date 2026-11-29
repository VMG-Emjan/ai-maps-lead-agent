// browser_evaluate ile enjekte et. Maps arama feed'ini sonuna kadar kaydırır.
async () => {
  const feed = document.querySelector('div[role="feed"]');
  if(!feed) return 'no feed';
  let last = 0, stable = 0;
  for (let i = 0; i < 25; i++) {
    feed.scrollTop = feed.scrollHeight;
    await new Promise(r => setTimeout(r, 1200));
    const n = feed.querySelectorAll('a.hfpxzc').length;
    const end = document.body.innerText.includes('Listenin sonuna ulaştınız');
    stable = (n === last) ? stable + 1 : 0;
    last = n;
    if (end || stable >= 3) break;
  }
  return 'loaded cards: ' + last;
}
