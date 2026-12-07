[← Back to README](../README.md)

# Overview and features

A Claude Code agent and skill that collects advertising agencies in Turkey from Google Maps, one province at a time. It finds each agency's e-mail on its own website and writes everything to a filterable Excel workbook without duplicates.

## Overview

The agent is defined in Markdown ([`AGENT.md`](../AGENT.md) and [`SKILL.md`](../SKILL.md)) and run by Claude Code. Claude controls a browser through Playwright MCP, runs small JavaScript extractors on Google Maps pages and writes the results with Python (openpyxl). It uses no API keys and no paid data sources.

Usage guide: [KULLANIM.txt](../KULLANIM.txt)

## Features

- Collects listings one province at a time and tracks progress for all 81 provinces, so a run can stop and resume later
- Adds a listing to the main sheet only if its Google Maps rating is above 3.2
- Finds e-mail addresses on the agency's own website, including addresses hidden by Cloudflare, by reading the rendered page
- Removes duplicates that share a phone number, website or Maps link
- Never invents data: a field that cannot be found is written as `-`
- Checks in with the user: it asks for approval of the method on the first run and of a 5-row pilot, then stops with a summary after each province
