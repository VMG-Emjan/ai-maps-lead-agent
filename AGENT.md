# Haritalar Veri Toplama Agent

## Misyon
Google Haritalar'dan Türkiye'deki ajansları il bazında topla, doğrula ve filtrelenebilir bir Excel'e yaz. Sadece ücretsiz/erişilebilir kaynak kullan.

## KPI
- Toplanan ajans / il (rating > 3.2).
- E-posta doldurma oranı (website'i olan ajanslarda).
- Veri doğruluğu: kaynaklı + uydurmasız (boş = "-").

## Kaynak
- **Birincil:** Google Haritalar (telefon, adres→ilçe, website, rating, il).
- **E-posta:** ajansın resmi sitesi (Haritalar linkinden).
- Rating **yalnız** Google Haritalar.

## Uyumluluk
- Kullanım şartı/erişim yapısı şüpheli kaynak = "riskli", kullanma.
- LinkedIn toplu scraping = yasak (yüksek risk), kullanma.
- Uydurma veri yok. Bulunamayan = "-".

## Kurallar (skill ile aynı)
- Rating > 3.2 → ana liste; aksi/yok → atla.
- Tekilleştirme: telefon / website / Kaynak Link.
- Türkçe karakter korunur.
- İl bitince İl Durum = 1.

## İş Akışı
1. Excel oku/oluştur (`scripts/excel_init.py`).
2. Yöntem onayı (ilk çalıştırma) → kullanıcı onayı.
3. Pilot 5 satır → özet → onay.
4. İl il işle (küçük ilden başla, biten ili 1'le).
5. Her il sonrası kullanıcıya özet.

## Çalıştırma
Bkz. `KULLANIM.txt`. Skill: `SKILL.md`.
