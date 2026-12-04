# Google Maps Agency Lead Agent

> 🇹🇷 **Türkçe sürüm:** Bu projenin Türkçe belgeli hâli [Releases → Türkçe sürüm](https://github.com/VMG-Emjan/ai-maps-lead-agent/releases/tag/turkce) altında. *(A Turkish-language edition is available under Releases.)*

A Claude Code agent and skill that collects advertising agencies in Turkey from Google Maps, one province at a time. It finds each agency's e-mail on its own website and writes everything to a filterable Excel workbook without duplicates.

<!-- TODO: add demo GIF here -->

## Overview

The agent is defined in Markdown ([`AGENT.md`](AGENT.md) and [`SKILL.md`](SKILL.md)) and run by Claude Code. Claude controls a browser through Playwright MCP, runs small JavaScript extractors on Google Maps pages and writes the results with Python (openpyxl). It uses no API keys and no paid data sources.

Usage guide: [KULLANIM.txt](KULLANIM.txt)

## Features

- Collects listings one province at a time and tracks progress for all 81 provinces, so a run can stop and resume later
- Adds a listing to the main sheet only if its Google Maps rating is above 3.2
- Finds e-mail addresses on the agency's own website, including addresses hidden by Cloudflare, by reading the rendered page
- Removes duplicates that share a phone number, website or Maps link
- Never invents data: a field that cannot be found is written as `-`
- Checks in with the user: it asks for approval of the method on the first run and of a 5-row pilot, then stops with a summary after each province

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

## Rules

These rules come from `AGENT.md` and `SKILL.md`:

- Ratings come only from Google Maps.
- No invented phone numbers, addresses or ratings. Anything missing is `-`.
- Only business listings are collected; the agent does not research individual people.
- Sources whose terms of use are unclear count as risky and are not used. Bulk LinkedIn scraping is not allowed.
- Business-directory sites and Maps ad-redirect links are not accepted as an agency's website.
- Turkish characters (İ, ı, ş, ğ, ç, ö, ü) are kept as they are.

Known problems and how the skill handles them:

- Sponsored results link through `google.com/aclk?...`, so they are not treated as real websites.
- If a site has an SSL certificate error, its e-mail is recorded as `-`.
- Turkish ratings use a decimal comma (`4,9`), which is converted before comparing.
- The district is parsed from `<District>/<Province>` in the address. In small provinces it is usually `Merkez` (the central district).

## Tech stack

Claude Code, Playwright MCP (`browser_navigate`, `browser_wait_for`, `browser_evaluate`), WebFetch, JavaScript for reading page content, and Python 3 with openpyxl.

## Getting started

You need Claude Code, a Playwright MCP server connected to Claude Code, and Python 3.

```bash
pip install openpyxl
python scripts/excel_init.py "Turkiye Agent.xlsx"   # optional: create an empty workbook
```

Open the folder in Claude Code and ask:

```
Read SKILL.md and run the Haritalar Veri Toplama flow.
Output: Turkiye Agent.xlsx. Start with <province>.
```

`SKILL.md` has Claude Code skill frontmatter (`name: haritalar-veri-toplama`), so you can also install it as a skill. `write_rows.py` is a template: for each province, the agent fills in the `ROWS` list and runs `python scripts/write_rows.py "<workbook>.xlsx" "<province>"`. Before writing, the script checks the rating threshold again and skips duplicates.

## Project structure

```
AGENT.md              mission, KPIs, compliance rules, workflow
SKILL.md              skill definition: rules, per-province flow, known problems
KULLANIM.txt          usage guide
scripts/
├── scroll_feed.js    scrolls the Maps results list to the end
├── extract_cards.js  reads all result cards (name, rating, site, link)
├── extract_place.js  reads a listing's page (phone, address, site, rating)
├── extract_email.js  finds e-mail addresses on a page (mailto: links and pattern match)
├── excel_init.py     creates the workbook and the 81-province progress sheet
└── write_rows.py     adds rows (with dedupe and rating filter) and marks the province done
```

## Status and limitations

- The extractors depend on Google Maps CSS class names and Turkish interface text (for example `Web Sitesi` and the end-of-list message). Maps must be in Turkish, and the scripts can break when Google changes its page code.
- Scrolling stops after 25 rounds, or earlier once no new results load.
- The search term only looks for advertising agencies. To collect another business type, change it in `SKILL.md`.
- No sample data is included (`*.xlsx` is gitignored).
- Follow Google's terms of service and data-protection law when you use the collected data.
