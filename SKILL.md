---
name: haritalar-veri-toplama
description: Google Haritalar'dan Türkiye'deki ajans/firma verisi toplar (telefon, website, il, ilçe, rating) ve resmi siteden e-posta çeker. Sonucu filtrelenebilir .xlsx tablosuna yazar, 81 il ilerleme takibi tutar. Playwright MCP kullanır. Tetikleyici: "harita veri topla", "ajans tara", "il il ajans çek", /haritalar-veri-toplama.
---

# Haritalar Veri Toplama Skill

Google Haritalar'dan il bazında ajans verisi toplar. Sadece **Playwright MCP** + **WebFetch** + **Python(openpyxl)** kullanır. API key yok, ücretsiz.

## Çıktı Excel Yapısı

Sheet **Ajanslar** (8 sütun):
`Marka Ismi | Telefon no | E-Mail | WebSitesi | İl | İlçe | Rating | Kaynak Link`

Sheet **İl Durum** (ilerleme takibi):
`Plaka | İl | Durum | Bulunan Ajans | Son Güncelleme`
- Durum: `1` = il bitti, `0` = yapılmadı.

## Zorunlu Kurallar

1. **Rating kaynağı = Google Haritalar.** Başka rating kaynağı kullanma.
2. **Rating > 3.2 olanlar ana listeye** (`Ajanslar`) girer. `<= 3.2` veya **rating yok** olan ana listeye girmez.
3. **Uydurma yasak.** Bulunamayan her alan = `"-"`. Telefon/adres/rating uydurma.
4. Türkçe karakterleri koru (İ, ı, ş, ğ, ç, ö, ü).
5. Kişi ismi araştırma. Not/adres/rating-kaynağı sütunu yok.
6. Aynı işletmeyi telefon / website / Kaynak Link ile tekilleştir.
7. Bir il bitince `İl Durum`'da o ili `1` işaretle, `Bulunan Ajans` sayısını ve tarihi yaz.

## İş Akışı (il başına)

1. Maps ara: `https://www.google.com/maps/search/reklam+ajansı+<İL>`
2. 3 sn bekle (`browser_wait_for time:3`).
3. Feed'i sonuna kadar kaydır → `scripts/scroll_feed.js` enjekte et (`browser_evaluate`).
4. Tüm kartları çek → `scripts/extract_cards.js` (name, rating, site, link).
5. Rating > 3.2 filtrele. Rating yok/<=3.2 → atla.
6. Her kalan ajansın place sayfasına git, detay çek → `scripts/extract_place.js` (telefon, adres→ilçe parse, website, rating).
7. Website varsa e-posta çek: önce `WebFetch <site>/iletisim`, olmazsa `WebFetch <site>/contact` veya kök; cloudflare/maskeli ise Playwright `browser_navigate` + `scripts/extract_email.js` (DOM mailto/regex). SSL/cert/404 hatası → `-`, uydurma yok.
8. `scripts/write_rows.py` ile satırları yaz + `İl Durum` işaretle.

## Bilinen Tuzaklar (sahada öğrenildi)

- Maps reklam (sponsorlu) sonuçlarında `site` alanı `google.com/aclk?...` reklam linki olur → gerçek site değil, `-` yaz.
- `firmasec.com`, dizin siteleri ajansın kendi sitesi değil → website kabul etme, `-`.
- Bazı siteler SSL cert hatası verir (`ERR_TLS_CERT_ALTNAME_INVALID`, `ERR_CERT_COMMON_NAME_INVALID`) → e-posta çekilemez, `-`.
- E-posta cloudflare ile maskeli (`/cdn-cgi/l/email-protection`) → WebFetch göremez, Playwright DOM'dan mailto oku.
- Adres formatı `... <İlçe>/<İl>` → ilçeyi regex ile ayıkla: `([A-Za-zÇĞİÖŞÜçğıöşü]+)\s*/<İl>`. Küçük illerde ilçe = `Merkez`.
- Rating Türkçe locale: `4,9` (virgül). Float'a çevirirken `,`→`.`.
- read_only openpyxl `max_row=None` döner; normal load kullan.

## Script Dosyaları

- `scripts/scroll_feed.js` — feed'i sonuna kadar kaydırır.
- `scripts/extract_cards.js` — arama feed'inden tüm kartları çeker.
- `scripts/extract_place.js` — place sayfasından detay çeker.
- `scripts/extract_email.js` — DOM'dan e-posta çeker.
- `scripts/excel_init.py` — boş Excel + 81 il İl Durum tablosu kurar.
- `scripts/write_rows.py` — satır ekler + İl Durum işaretler (örnek/şablon).
