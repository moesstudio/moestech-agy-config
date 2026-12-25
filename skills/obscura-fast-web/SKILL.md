---
name: obscura-fast-web
description: "Use Obscura (~/.local/bin/obscura) for ultra-fast headless web fetching, JS-rendered page reading, DOM/link/markdown extraction, bulk scraping, stealth requests, and headless CDP automation whenever faster than launching a full GUI browser."
date_added: 2026-12-25
source_type: custom
author: MoesTech
---

# Obscura Fast Headless Web Automation

## When to Use Obscura vs. Persistent Browser

- **Use Obscura (`~/.local/bin/obscura`)** when:
  - Reading public or JavaScript-rendered webpages (`--dump markdown`, `--dump text`, `--dump links`, `--dump html`).
  - Extracting structured data or running JS expressions (`-e "<js>"`) or CSS selectors (`--selector "<css>"`).
  - Scraping multiple URLs in parallel (`obscura scrape --concurrency 10 ...`).
  - Fetching pages with stealth/anti-bot protection (`--stealth`).
  - Inspecting local/LAN dev apps such as `localhost` or `10.0.0.1` (must pass `--allow-private-network`).
  - Running lightweight headless CDP automation (`obscura serve --port 9222` + CDP attach).
- **Use Brave / persistent GUI browser** when:
  - The task requires existing logged-in user sessions (e.g., GitHub, Gmail, web portals already signed in on Brave) or visible interactive browsing.

## Core Commands

Always invoke via `~/.local/bin/obscura` (safe even in non-interactive shells where `~/.zshrc` is not sourced):

```bash
# Fast rendered Markdown / text / links dump
~/.local/bin/obscura fetch --dump markdown -q "https://example.com"
~/.local/bin/obscura fetch --dump text --selector "main" -q "https://example.com"
~/.local/bin/obscura fetch --dump links -q "https://example.com"

# Raw binary/JSON/HTML without JS layer
~/.local/bin/obscura fetch --dump original -q "https://example.com/data.json"

# Stealth mode for anti-bot sites
~/.local/bin/obscura fetch --stealth --dump markdown -q "https://target-site.com"

# Local/LAN development targets (localhost, 10.0.0.1, 192.168.x.y)
~/.local/bin/obscura fetch --allow-private-network --dump text -q "http://10.0.0.1:8080"

# Parallel multi-URL scrape (JSON output)
~/.local/bin/obscura scrape --concurrency 10 --format json -q "https://url1" "https://url2"

# Headless CDP server (for interactive Playwright/CDP attach)
~/.local/bin/obscura serve --port 9222 --stealth -q
```

## Guardrails

- Pass `-q` to keep stdout clean for parsing.
- Only add `--allow-private-network` when intentionally targeting localhost or private LAN services.
- Respect `--obey-robots` when doing automated crawling on external sites.
