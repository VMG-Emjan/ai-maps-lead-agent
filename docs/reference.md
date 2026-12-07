[← Back to README](../README.md)

# Setup and reference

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
