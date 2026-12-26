# logiover — Official Python SDK for 88+ Edge REST APIs & 329+ Cloud Web Scrapers (`v1.3.1`)

Zero-dependency Python client (`urllib` stdlib) for integrating **[Logiover's 88+ real-time JSON REST APIs](https://logiover.com/apis/)** across [RapidAPI](https://rapidapi.com/user/logiover) and [API.market (79+ Approved)](https://api.market/store/logiover), plus **[329+ Pay-Per-Event bulk web scrapers & Standby Server APIs](https://logiover.com/scrapers/)** on [Apify Store](https://apify.com/logiover).

- **Full REST API & OpenAPI 3.1 Reference (88 APIs):** https://logiover.com/apis/
- **6 Industry Architecture Blueprints (AI/RAG, European KYB, Central Banks, E-Commerce, B2B Leads, PropTech/Solar):** https://logiover.com/use-cases/
- **88 Ready-to-Import n8n AI Agent & Data Workflows (MIT):** https://github.com/logiover/n8n-ai-agent-data-workflows
- **8 Free Browser Developer Tools (IBAN, EU VAT, AI Robots.txt, cURL, JSON-to-CSV, MCP Builder):** https://logiover.com/tools/
- **API & Web Scraper Benchmarks (Firecrawl, SerpAPI, Bright Data, OpenCorporates, PVWatts):** https://logiover.com/alternatives/
- **329+ Cloud Web Scrapers Directory:** https://logiover.com/scrapers/
- **485+ Developer Guides & Competitor-Alternative Blueprints:** https://logiover.com/guides/
- **75-Tool MCP Server for Claude, Cursor & Windsurf (`v1.11.0`):** https://github.com/logiover/logiover-mcp-server ([Glama Listing](https://glama.ai/mcp/servers/logiover/logiover-mcp-server))
- **LLM / Autonomous Agent Discovery (`llms.txt`):** https://logiover.com/llms.txt

## Installation

```bash
pip install --upgrade logiover
```

## What's New in `v1.3.1`

- **Solar PV Compass Azimuth & Custom Tilt:** `api.solar_pv_estimate(34.05, -118.24, capacity_kwp=6.5, tilt=30, azimuth=180)` (180° = South, 0° = North — Hay-Davies 48-step POA irradiance)
- **6 Industry Solution Blueprints & 88 Ready-to-Import n8n Workflows:** Linked directly in package metadata for AI/RAG, European KYB, Central Banks, E-Commerce, B2B Lead Enrichment, and PropTech/Solar teams.

### Included Since `v1.3.0`

- **Bank of Canada CORRA, Policy Rate, CAD FX & Core CPI:** `api.boc_rates_latest()`
- **ECB Euro Short-Term Rate (€STR), AAA Euro Yield Curve & Euribor:** `api.ecb_estr_latest(days=10)`
- **Rooftop Solar PV kWh Output, Tilted Irradiance & 90m DEM Elevation:** `api.solar_pv_estimate(37.7749, -122.4194, capacity_kwp=6.5)`
- **Finland PRH Company Registry (Y-tunnus, FI EU VAT & Prepayment Tax KYB):** `api.finland_company_prh("0112038-9")`
- **Czech ARES Company Registry (8-Digit ICO, CZ VAT, Directors & Capital):** `api.czech_company_ares("00177041")`

### Also Included Since `v1.2.0`

- **Federal Reserve SOFR, EFFR & SOMA Balance Sheet Rates:** `api.nyfed_rates_latest()`
- **US FEMA Disasters & ZIP Flood/Hurricane Property Damage:** `api.fema_zip_housing_damage("33908")`
- **France Company Registry (15M+ SIREN/SIRET, VAT & Directors):** `api.france_company_siren("775670417")`
- **Norway BRREG Company Registry (Org Number, CEO & Board):** `api.norway_company_brreg("923609016")`
- **UK HM Land Registry House Price Index (UKHPI Valuations):** `api.uk_house_prices_region("manchester")`

### Also Included Since `v1.1.0`

- **Domain WHOIS, RDAP Expiry & IP Netblock Intel:** `api.whois_domain("cloudflare.com")`, `api.domain_expiry_check("cloudflare.com")`, `api.ip_netblock_rdap("1.1.1.1")`
- **DMARC, SPF (10-Lookup), DKIM & BIMI Email Security Audit:** `api.email_security_audit("stripe.com")`
- **PubMed & Europe PMC 37M+ Biomedical Literature:** `api.pubmed_search("semaglutide cardiovascular")`
- **PeeringDB Colocation Data Centers, IXPs & Carrier ASN:** `api.peeringdb_asn(13335)`
- **US Census Street Geocoder & 11/15-Digit FIPS Tracts (HMDA/CRA):** `api.us_census_fips_geocode("4600 Silver Hill Rd, Washington, DC 20233")`
- **Live Google SERP Search Helper:** `api.google_serp("best mcp servers for claude")`

## 1. Real-Time Edge REST APIs (`RapidApiClient`)

Every REST API includes a **$0/month BASIC plan** on RapidAPI so you can test live payloads immediately:

```python
import os
from logiover import RapidApiClient

api = RapidApiClient(api_key=os.environ["RAPIDAPI_KEY"])

# 1) Authoritative IANA/TLD RDAP domain registration age & expiry risk
rdap = api.whois_domain("cloudflare.com")

# 2) Full 0-100 DMARC, SPF (10-lookup check), DKIM RSA bits, BIMI & MTA-STS audit
mail_audit = api.email_security_audit("github.com")

# 3) Search 37M+ peer-reviewed PubMed / MEDLINE biomedical papers in clean JSON
papers = api.pubmed_search("crispr gene editing", limit=5)

# 4) Geocode US street address to 11-digit Census Tract & 15-digit Block FIPS GEOID
fips = api.us_census_fips_geocode("1600 Pennsylvania Ave NW, Washington, DC 20500")

# 5) Inspect carrier/cloud ASN IXP ports & colocation facilities (PeeringDB)
asn = api.peeringdb_asn(13335)

# 6) EU VIES VAT verification, OSV SBOM audit, YouTube Transcript & Web-to-Markdown
vies = api.eu_vat_verify("IE6388047V")
md = api.url_to_markdown("https://example.com")
yt = api.youtube_transcript("dQw4w9WgXcQ")
```

### Flagship Real-Time REST APIs Included

| Domain | RapidAPI Host | Docs & n8n Template |
|---|---|---|
| **Domain WHOIS, RDAP Expiry & IP Netblock** | `domain-whois-rdap-expiry-registrar-ip-netblock-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/domain-whois-rdap-expiry-registrar-ip-netblock-api/) |
| **DMARC, SPF, DKIM & BIMI Email Security Audit** | `dmarc-spf-dkim-bimi-email-security-audit-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/dmarc-spf-dkim-bimi-email-security-audit-api/) |
| **PubMed Biomedical Literature & Citations (37M+)** | `pubmed-biomedical-research-abstracts-citations-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/pubmed-biomedical-research-abstracts-citations-api/) |
| **Global Data Centers, IXP Peering & Carrier ASN** | `global-data-centers-ixp-peering-carrier-asn-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/global-data-centers-ixp-peering-carrier-asn-api/) |
| **US Census Street Geocoder & FIPS Tracts (HMDA)** | `us-census-street-geocoder-fips-tracts-counties-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/us-census-street-geocoder-fips-tracts-counties-api/) |
| **Web URL to Clean LLM Markdown** | `web-page-to-clean-llm-markdown-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/web-page-to-clean-llm-markdown-api/) |
| **YouTube Transcript & Chapters** | `youtube-transcript-chapters-video-data.p.rapidapi.com` | [Docs](https://logiover.com/apis/youtube-transcript-chapters-video-data/) |
| **Google SERP & AI Overview Real-Time Scraper** | `google-serp-ai-overview-real-time-scraper.p.rapidapi.com` | [Docs](https://logiover.com/apis/google-serp-ai-overview-real-time-scraper/) |
| **EU VAT Validator (Live VIES) & Tax IDs** | `eu-vat-number-validator-global-tax-id-verification-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/eu-vat-number-validator-global-tax-id-verification-api/) |
| **Open-Source Package & SBOM Security (OSV)** | `open-source-package-vulnerability-sbom-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/open-source-package-vulnerability-sbom-api/) |
| **CISA KEV & FIRST.org EPSS CVE Triage** | `cisa-kev-epss-exploit-score-cve-threat-intel-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/cisa-kev-epss-exploit-score-cve-threat-intel-api/) |
| **SEC EDGAR Filings & XBRL Financials** | `sec-edgar-filings-xbrl-financials-api.p.rapidapi.com` | [Docs](https://logiover.com/apis/sec-edgar-filings-xbrl-financials-api/) |
| **Company Domain to Email & Socials** | `company-domain-to-email-socials-finder.p.rapidapi.com` | [Docs](https://logiover.com/apis/company-domain-to-email-socials-finder/) |

## 2. Bulk 10,000+ Row Cloud Web Scrapers (`ApifyScraperClient`)

Trigger any of our **329+ Pay-Per-Event cloud scrapers** (`logiover/<slug>`) synchronously and receive normalized JSON dictionaries with zero local browser dependencies:

```python
import os
from logiover import ApifyScraperClient

scrapers = ApifyScraperClient(token=os.environ["APIFY_TOKEN"])

# Run any logiover/* scraper (e.g. google-ads-transparency-scraper, fiverr-scraper, kalshi-scraper)
rows = scrapers.run_sync("google-ads-transparency-scraper", {"domains": ["nike.com"], "maxItems": 25})
print(f"Extracted {len(rows)} records:", rows[0])
```

## License

MIT — https://logiover.com
