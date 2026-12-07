[← Back to README](../README.md)

# How it works

## How it works

For each province:

1. Search `https://www.google.com/maps/search/reklam+ajansı+<province>` ("advertising agency") and wait 3 seconds.
2. `scroll_feed.js` scrolls the results list to the end.
3. `extract_cards.js` collects the name, rating, website and Maps link from each result and drops sponsored ad links.
4. Keep only listings rated above 3.2.
5. `extract_place.js` reads each listing's page for the phone number, address, website and rating. The district is taken from the address.
6. To find an e-mail, fetch `<site>/iletisim`, then `<site>/contact` or the home page. If the address is hidden, open the page in the browser and run `extract_email.js`, which reads `mailto:` links and matches e-mail patterns.
7. `write_rows.py` adds the rows and marks the province as done.

Output workbook:

| Sheet | Columns |
|---|---|
| `Ajanslar` (agencies) | `Marka Ismi` (brand), `Telefon no`, `E-Mail`, `WebSitesi`, `İl` (province), `İlçe` (district), `Rating`, `Kaynak Link` (Maps URL) |
| `İl Durum` (progress) | `Plaka` (plate code), `İl`, `Durum` (1 = done, 0 = pending), `Bulunan Ajans` (agencies found), `Son Güncelleme` (last updated) |
