# -*- coding: utf-8 -*-
"""Bir ilin ajanslarini Excel'e yazar + Il Durum'u isaretler.
Sablon: agent her il icin ROWS listesini doldurup calistirir.

ROW alanlari (sira): marka, telefon, email, website, il, ilce, rating, kaynak_link
Bos alan = "" -> otomatik "-" olur.
Kural: sadece rating > 3.2 olanlari ana listeye koy (agent filtreler).
"""
import sys
import openpyxl

XLSX = sys.argv[1] if len(sys.argv) > 1 else "Turkiye Agent.xlsx"
IL = sys.argv[2] if len(sys.argv) > 2 else None  # Il Durum isaretlemek icin

# ---- Agent bu listeyi doldurur ----
ROWS = [
    # ("Marka", "0xxx", "info@...", "https://...", "İl", "İlçe", "5,0", "https://maps..."),
]
# -----------------------------------

def dash(v):
    return v if v not in (None, "") else "-"

def main():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb['Ajanslar']

    # tekillestirme anahtarlari (telefon/website/link)
    seen = set()
    for r in ws.iter_rows(min_row=2, values_only=True):
        for key in (r[1], r[3], r[7]):
            if key and key != "-":
                seen.add(str(key).strip().lower())

    r = ws.max_row + 1
    added = 0
    for row in ROWS:
        keys = [str(row[1]).strip().lower(), str(row[3]).strip().lower(), str(row[7]).strip().lower()]
        if any(k and k != "-" and k in seen for k in keys):
            continue  # tekrar, atla
        try:
            rating_val = float(str(row[6]).replace(',', '.'))
        except (ValueError, TypeError):
            continue  # rating yok -> ana listeye girmez
        if rating_val <= 3.2:
            continue
        for c, v in enumerate(row, 1):
            ws.cell(r, c, dash(v))
        for k in keys:
            if k and k != "-":
                seen.add(k)
        r += 1
        added += 1

    if IL:
        d = wb['İl Durum']
        import datetime
        for rr in range(2, d.max_row + 1):
            if d.cell(rr, 2).value == IL:
                d.cell(rr, 3, 1)
                d.cell(rr, 4, added)
                d.cell(rr, 5, datetime.date.today().isoformat())

    wb.save(XLSX)
    print(f"{IL or '?'}: {added} ajans yazildi.")

if __name__ == "__main__":
    main()
