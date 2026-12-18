# logiover — Official Python Client for 73+ Edge REST APIs & 329+ Cloud Web Scrapers

Zero-dependency Python client (`urllib` stdlib) for integrating **[Logiover's 73+ real-time JSON REST APIs](https://logiover.com/apis/)** (hosted across [RapidAPI](https://rapidapi.com/user/logiover) and [API.market](https://api.market/store/logiover)) and **[329+ Pay-Per-Event bulk web scrapers & Standby Server APIs](https://logiover.com/scrapers/)** on [Apify Store](https://apify.com/logiover).

- **Full REST API & OpenAPI 3.1 Reference:** https://logiover.com/apis/
- **329+ Cloud Web Scrapers Directory:** https://logiover.com/scrapers/
- **419+ Developer Guides & Blueprints:** https://logiover.com/guides/
- **60-Tool MCP Server for Claude, Cursor & Windsurf:** https://github.com/logiover/logiover-mcp-server
- **LLM / AI Agent Discovery (`llms.txt`):** https://logiover.com/llms.txt

## Installation

```bash
pip install logiover
```

## 1. Real-Time Edge REST APIs (`RapidApiClient`)

Every REST API offers a **$0/month BASIC plan** on RapidAPI so you can test live payloads immediately:

```python
import os
from logiover import RapidApiClient

api = RapidApiClient(api_key=os.environ["RAPIDAPI_KEY"])

# 1) Live EU Commission VIES VAT number verification & B2B reverse-charge check
vies = api.eu_vat_verify("IE6388047V")
print(vies)

# 2) Open-source SBOM dependency vulnerability audit (Google/OpenSSF OSV.dev)
audit = api.osv_batch_audit([
    {"ecosystem": "PyPI", "name": "jinja2", "version": "3.1.2"},
    {"ecosystem": "npm", "name": "lodash", "version": "4.17.19"},
])
print(audit)

# 3) Convert any URL to clean, token-optimized Markdown for RAG & LLM agents
md = api.url_to_markdown("https://example.com")

# 4) Call ANY of the 73+ Logiover RapidAPI hosts generically
eurostat = api.call(
    host="eu-economic-indicators-hicp-inflation-gdp-stats-api.p.rapidapi.com",
    path="/compare",
    params={"countries": "DE,FR,ES,IT,NL", "indicator": "inflation"},
)
```

### Popular Real-Time REST APIs Included

| Domain | RapidAPI Host | Docs & n8n Template |
|---|---|---|
| **Web URL to Clean LLM Markdown** | `web-page-to-clean-llm-markdown-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/web-page-to-clean-llm-markdown-api/) |
| **YouTube Transcript & Chapters** | `youtube-transcript-chapters-video-data.p.rapidapi.com` | [Docs](https://logiover.com/apis/youtube-transcript-chapters-video-data/) |
| **EU VAT Validator (Live VIES) & Tax IDs** | `eu-vat-number-validator-global-tax-id-verification-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/eu-vat-number-validator-global-tax-id-verification-api/) |
| **Open-Source Package & SBOM Security (OSV)** | `open-source-package-vulnerability-sbom-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/open-source-package-vulnerability-sbom-api/) |
| **CISA KEV & FIRST.org EPSS CVE Triage** | `cisa-kev-epss-exploit-score-cve-threat-intel-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/cisa-kev-epss-exploit-score-cve-threat-intel-api/) |
| **SEC EDGAR Filings & XBRL Financials** | `sec-edgar-filings-xbrl-financials-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/sec-edgar-filings-xbrl-financials-api/) |
| **Eurostat EU HICP Inflation & GDP** | `eu-economic-indicators-hicp-inflation-gdp-stats-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/eu-economic-indicators-hicp-inflation-gdp-stats-api/) |
| **UK Street Crime & Safety Score (0-100)** | `uk-street-crime-neighborhood-safety-police-data-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/uk-street-crime-neighborhood-safety-police-data-api/) |
| **UK FSA Food Hygiene Ratings (600k+)** | `uk-food-hygiene-ratings-restaurant-inspections-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/uk-food-hygiene-ratings-restaurant-inspections-api/) |
| **Company Domain to Email & Socials** | `company-domain-to-email-socials-finder.p.rapidapi.com` | [Docs](https://logiover.com/apis/company-domain-to-email-socials-finder/) |
| **NIH PubChem Compounds & Lipinski** | `pubchem-chemical-compounds-molecular-properties-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/pubchem-chemical-compounds-molecular-properties-api/) |

## 2. Bulk 10,000+ Row Cloud Web Scrapers (`ApifyScraperClient`)

Trigger any of our **329+ Pay-Per-Event cloud scrapers** (`logiover/<slug>`) synchronously and receive normalized JSON dictionaries with zero local browser dependencies:

```python
import os
from logiover import ApifyScraperClient

scrapers = ApifyScraperClient(token=os.environ["APIFY_TOKEN"])

# Run any logiover/* scraper synchronously (e.g. kalshi-scraper, fiverr-scraper, importyeti-scraper)
rows = scrapers.run_sync("kalshi-scraper", {"maxItems": 25})
print(f"Extracted {len(rows)} records:", rows[0])
```

## License

MIT — https://logiover.com
