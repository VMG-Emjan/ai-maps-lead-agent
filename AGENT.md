# Haritalar Veri Toplama Agent (Maps Data Collection Agent)

## Mission
Collect agencies in Turkey from Google Maps (Google Haritalar), province by province, verify them and write them to a filterable Excel workbook. Use only free/accessible sources.

## KPIs
- Agencies collected per province (rating > 3.2).
- E-mail fill rate (for agencies that have a website).
- Data accuracy: sourced + nothing invented (empty = "-").

## Sources
- **Primary:** Google Maps (phone, address→district, website, rating, province).
- **E-mail:** the agency's official website (from the Maps link).
- Rating comes **only** from Google Maps.

## Compliance
- A source with questionable terms of use/access structure = "risky", do not use it.
- Bulk LinkedIn scraping = prohibited (high risk), do not use it.
- No invented data. Anything not found = "-".

## Rules (same as the skill)
- Rating > 3.2 → main list; otherwise/none → skip.
- Deduplication: phone / website / Kaynak Link (source link).
- Turkish characters are preserved.
- When a province is finished, İl Durum (province status) = 1.

## Workflow
1. Read/create the Excel workbook (`scripts/excel_init.py`).
2. Method approval (first run) → user approval.
3. Pilot of 5 rows → summary → approval.
4. Process province by province (start with a small province, mark each finished province with 1).
5. Summary to the user after each province.

## Running
See `KULLANIM.txt`. Skill: `SKILL.md`.
