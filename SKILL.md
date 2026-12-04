---
name: haritalar-veri-toplama
description: Collects agency/company data in Turkey from Google Maps (phone, website, province, district, rating) and pulls the e-mail from the official website. Writes the result to a filterable .xlsx workbook and keeps progress tracking for all 81 provinces. Uses Playwright MCP. Triggers: "harita veri topla", "ajans tara", "il il ajans çek", "collect map data", "scan agencies", "pull agencies province by province", /haritalar-veri-toplama.
---

# Haritalar Veri Toplama Skill (Maps Data Collection)

Collects agency data from Google Maps (Google Haritalar), province by province. Uses only **Playwright MCP** + **WebFetch** + **Python (openpyxl)**. No API key, free.

## Output Excel structure

Sheet **Ajanslar** (agencies, 8 columns):
`Marka Ismi | Telefon no | E-Mail | WebSitesi | İl | İlçe | Rating | Kaynak Link`

Sheet **İl Durum** (progress tracking):
`Plaka | İl | Durum | Bulunan Ajans | Son Güncelleme`
- Durum (status): `1` = province finished, `0` = not done.

## Mandatory rules

1. **Rating source = Google Maps.** Do not use any other rating source.
2. **Listings with rating > 3.2 go into the main list** (`Ajanslar`). Listings with `<= 3.2` or **no rating** do not go into the main list.
3. **Inventing data is forbidden.** Every field that cannot be found = `"-"`. Do not invent phone/address/rating.
4. Preserve Turkish characters (İ, ı, ş, ğ, ç, ö, ü).
5. Do not research person names. There is no notes/address/rating-source column.
6. Deduplicate the same business by phone / website / Kaynak Link.
7. When a province is finished, mark it `1` in `İl Durum`, and write the `Bulunan Ajans` (agencies found) count and the date.

## Workflow (per province)

1. Search Maps: `https://www.google.com/maps/search/reklam+ajansı+<İL>`
2. Wait 3 s (`browser_wait_for time:3`).
3. Scroll the feed to the end → inject `scripts/scroll_feed.js` (`browser_evaluate`).
4. Pull all cards → `scripts/extract_cards.js` (name, rating, site, link).
5. Filter rating > 3.2. No rating / <= 3.2 → skip.
6. Go to the place page of each remaining agency and pull details → `scripts/extract_place.js` (phone, address→district parse, website, rating).
7. If there is a website, pull the e-mail: first `WebFetch <site>/iletisim`, if that fails `WebFetch <site>/contact` or the root; if it is Cloudflare-protected/masked, use Playwright `browser_navigate` + `scripts/extract_email.js` (DOM mailto/regex). SSL/cert/404 error → `-`, nothing invented.
8. Write the rows with `scripts/write_rows.py` + mark `İl Durum`.

## Known pitfalls (learned in the field)

- In Maps ad (sponsored) results, the `site` field is a `google.com/aclk?...` ad link → not a real site, write `-`.
- `firmasec.com` and directory sites are not the agency's own website → do not accept them as the website, `-`.
- Some sites return SSL cert errors (`ERR_TLS_CERT_ALTNAME_INVALID`, `ERR_CERT_COMMON_NAME_INVALID`) → the e-mail cannot be pulled, `-`.
- E-mail masked by Cloudflare (`/cdn-cgi/l/email-protection`) → WebFetch cannot see it, read the mailto from the DOM with Playwright.
- Address format `... <İlçe>/<İl>` → extract the district with a regex: `([A-Za-zÇĞİÖŞÜçğıöşü]+)\s*/<İl>`. In small provinces the district = `Merkez`.
- Ratings use the Turkish locale: `4,9` (comma). When converting to float, `,`→`.`.
- read_only openpyxl returns `max_row=None`; use a normal load.

## Script files

- `scripts/scroll_feed.js` — scrolls the feed to the end.
- `scripts/extract_cards.js` — pulls all cards from the search feed.
- `scripts/extract_place.js` — pulls details from the place page.
- `scripts/extract_email.js` — pulls e-mails from the DOM.
- `scripts/excel_init.py` — sets up an empty Excel workbook + the 81-province İl Durum sheet.
- `scripts/write_rows.py` — adds rows + marks İl Durum (example/template).
