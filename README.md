<div align="center">

<img src="docs/assets/logo.svg" alt="Google Maps Agency Lead Agent logo" width="120">

# Google Maps Agency Lead Agent

**Every advertising agency in Turkey, one province at a time, in one clean workbook.**

A Claude Code agent and skill that reads Google Maps listings, finds each agency's e-mail on its own site<br />
and writes a filterable, duplicate-free Excel workbook with an 81-province progress sheet.

[![Claude Code](https://img.shields.io/badge/Claude%20Code-skill%20%2B%20agent-d97757?style=flat-square)](SKILL.md)
[![Playwright MCP](https://img.shields.io/badge/Playwright-MCP-2ead33?style=flat-square)](https://github.com/microsoft/playwright-mcp)
[![Python](https://img.shields.io/badge/Python-3%20%2B%20openpyxl-3776ab?style=flat-square&logo=python&logoColor=white)](scripts/)
[![No API keys](https://img.shields.io/badge/API%20keys-none-f4c430?style=flat-square)](docs/overview.md)

<sub>**English** · [Türkçe sürüm (Releases)](https://github.com/VMG-Emjan/ai-maps-lead-agent/releases/tag/turkce)</sub>

<a href="#get-started"><img alt="Get started" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="docs/safety.md"><img alt="Rules" src="https://img.shields.io/badge/Rules-24292f?style=for-the-badge" height="40"></a> <a href="docs/architecture.md"><img alt="How it works" src="https://img.shields.io/badge/How%20it%20works-24292f?style=for-the-badge" height="40"></a>

<br />

<img src="docs/assets/hero.svg" alt="Province search, result cards, rating filter above 3.2, listing and website, write_rows.py with dedupe." width="1000" />

<sub>Search, filter, enrich, deduplicate, mark the province done.</sub>

<img src="docs/assets/readme/screen-workbook.jpg" alt="The two sheets of the workbook after excel_init.py and write_rows.py ran on fictitious rows." width="1000" />

<sub>Real workbook produced by `scripts/excel_init.py` and `scripts/write_rows.py` from fictitious rows (example.com, 555 numbers). Google Maps was not contacted.</sub>

</div>

## What the Maps Lead Agent does

Collecting agencies from Google Maps by hand is slow and full of duplicates and ad links. The agent is
defined in Markdown ([`AGENT.md`](AGENT.md), [`SKILL.md`](SKILL.md)); Claude drives a browser through
Playwright MCP, runs small JavaScript extractors and writes rows with Python. No API keys, no paid sources.

| Piece | What it does |
|---|---|
| `scroll_feed.js` | Scrolls the results list to the end |
| `extract_cards.js` | Name, rating, website and Maps link per card; drops sponsored `/aclk?` links |
| `extract_place.js` | Phone, address, website and rating from a listing page |
| `extract_email.js` | `mailto:` links and e-mail patterns, including Cloudflare-masked ones |
| `excel_init.py` | Creates the `Ajanslar` sheet and the 81-province `İl Durum` sheet |
| `write_rows.py` | Rating > 3.2 check, dedupe on phone / site / link, marks the province done |

## Get started

You need Claude Code, a connected Playwright MCP server and Python 3.

```bash
pip install openpyxl
python scripts/excel_init.py "Turkiye Agent.xlsx"   # optional: create an empty workbook
```

Then ask Claude Code: `Read SKILL.md and run the Haritalar Veri Toplama flow. Output: Turkiye Agent.xlsx. Start with <province>.`
More in [setup and reference](docs/reference.md#getting-started) and [KULLANIM.txt](KULLANIM.txt).

## Showcases

### Workbook setup and the row writer

<img src="docs/assets/readme/workbook.svg" alt="excel_init creates two sheets; write_rows with four test rows writes two, skips a duplicate and a 3.0 rating." width="800" />

<img src="docs/assets/readme/screen-write-rows.jpg" alt="Terminal output of excel_init.py and write_rows.py." width="800" />

<sub>Real output of both scripts. `write_rows.py` ran with its `ROWS` list filled with four fictitious rows, as the agent does per province.</sub>

### Sponsored links are not websites

<img src="docs/assets/readme/cards.svg" alt="extract_cards.js returns site null for a sponsored aclk link." width="800" />

<img src="docs/assets/readme/screen-extract-cards.jpg" alt="JSON output of extract_cards.js on a local fixture feed." width="800" />

<sub>Real output of `scripts/extract_cards.js`, run with Playwright on a local fixture page that copies the Maps feed markup with three fictitious cards.</sub>

## How it works

For each province the agent searches Maps, scrolls the feed, reads the cards, keeps ratings above 3.2, reads
each listing, looks for an e-mail on the agency's site and writes the rows.
[The seven steps and the workbook layout →](docs/architecture.md)

## Quality

- `excel_init.py`, `write_rows.py` and `extract_cards.js` were run for this README on fictitious data (screenshots above).
- There are no automated tests in the repository.

## Known limitations

- Extractors depend on Google Maps class names and Turkish interface text; Google can break them.
- The search term only looks for advertising agencies.
- Follow Google's terms of service and data-protection law when using collected data.

More in [status and limitations](docs/limitations.md).

## Documentation

| Page | Contents |
|---|---|
| [Overview and features](docs/overview.md) | What the agent is and its features |
| [How it works](docs/architecture.md) | Per-province flow and output workbook |
| [Rules](docs/safety.md) | Data rules and known problems |
| [Setup and reference](docs/reference.md) | Tech stack, getting started, project structure |
| [Status and limitations](docs/limitations.md) | Fragility, scope, sample data |
| [KULLANIM.txt](KULLANIM.txt) | Usage guide (Turkish) |
