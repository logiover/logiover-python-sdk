"""Official Python client SDK for Logiover REST APIs & Apify Cloud Scrapers."""

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Union

__version__ = "1.3.1"
__all__ = ["RapidApiClient", "ApifyScraperClient"]


class RapidApiClient:
    """Zero-dependency client for Logiover's 88+ edge REST APIs on RapidAPI."""

    def __init__(self, api_key: Optional[str] = None, timeout: int = 25) -> None:
        self.api_key = api_key or os.environ.get("RAPIDAPI_KEY", "")
        if not self.api_key:
            raise ValueError("Missing RapidAPI key: pass api_key=... or set RAPIDAPI_KEY.")
        self.timeout = timeout

    def call(
        self,
        host: str,
        path: str,
        method: str = "GET",
        params: Optional[Dict[str, Any]] = None,
        body: Optional[Dict[str, Any]] = None,
    ) -> Any:
        qs = f"?{urllib.parse.urlencode(params)}" if params else ""
        url = f"https://{host}/{path.lstrip('/')}{qs}"
        headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": host,
            "Accept": "application/json",
            "User-Agent": f"logiover-python/{__version__}",
        }
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            return payload.get("data", payload) if isinstance(payload, dict) else payload

    def url_to_markdown(self, url: str) -> Any:
        return self.call(
            "web-page-to-clean-llm-markdown-api.p.rapidapi.com",
            "/extract",
            params={"url": url},
        )

    def youtube_transcript(self, video_id_or_url: str, lang: str = "en") -> Any:
        return self.call(
            "youtube-transcript-chapters-video-data.p.rapidapi.com",
            "/transcript",
            params={"url_or_id": video_id_or_url, "lang": lang},
        )

    def google_serp(self, query: str, gl: str = "us", limit: int = 10) -> Any:
        return self.call(
            "google-serp-ai-overview-real-time-scraper.p.rapidapi.com",
            "/search",
            params={"q": query, "gl": gl, "limit": limit},
        )

    def whois_domain(self, domain: str) -> Any:
        return self.call(
            "domain-whois-rdap-expiry-registrar-ip-netblock-api.p.rapidapi.com",
            "/domain",
            params={"domain": domain},
        )

    def domain_expiry_check(self, domain: str) -> Any:
        return self.call(
            "domain-whois-rdap-expiry-registrar-ip-netblock-api.p.rapidapi.com",
            "/expiry-check",
            params={"domain": domain},
        )

    def ip_netblock_rdap(self, ip: str) -> Any:
        return self.call(
            "domain-whois-rdap-expiry-registrar-ip-netblock-api.p.rapidapi.com",
            "/ip-network",
            params={"ip": ip},
        )

    def email_security_audit(self, domain: str, selectors: Optional[str] = None) -> Any:
        params: Dict[str, Any] = {"domain": domain}
        if selectors:
            params["selectors"] = selectors
        return self.call(
            "dmarc-spf-dkim-bimi-email-security-audit-api.p.rapidapi.com",
            "/audit",
            params=params,
        )

    def pubmed_search(self, query: str, open_access_only: bool = False, limit: int = 10) -> Any:
        return self.call(
            "pubmed-biomedical-research-abstracts-citations-api.p.rapidapi.com",
            "/search",
            params={"q": query, "open_access_only": str(open_access_only).lower(), "limit": limit},
        )

    def peeringdb_asn(self, asn: Union[int, str]) -> Any:
        return self.call(
            "global-data-centers-ixp-peering-carrier-asn-api.p.rapidapi.com",
            "/asn",
            params={"asn": str(asn)},
        )

    def us_census_fips_geocode(self, address: str) -> Any:
        return self.call(
            "us-census-street-geocoder-fips-tracts-counties-api.p.rapidapi.com",
            "/geocode",
            params={"address": address},
        )

    def eu_vat_verify(self, vat_number: str) -> Any:
        return self.call(
            "eu-vat-number-validator-global-tax-id-verification-api.p.rapidapi.com",
            "/verify",
            params={"vat_number": vat_number},
        )

    def osv_batch_audit(self, packages: List[Dict[str, str]]) -> Any:
        return self.call(
            "open-source-package-vulnerability-sbom-api.p.rapidapi.com",
            "/batch-audit",
            method="POST",
            body={"packages": packages},
        )

    def uk_postcode_crime(self, postcode: str) -> Any:
        return self.call(
            "uk-street-crime-neighborhood-safety-police-data-api.p.rapidapi.com",
            "/street-crimes",
            params={"postcode": postcode},
        )

    def domain_to_emails(self, domain: str) -> Any:
        return self.call(
            "company-domain-to-email-socials-finder.p.rapidapi.com",
            "/enrich",
            params={"domain": domain},
        )


    def nyfed_rates_latest(self) -> Any:
        return self.call(
            "federal-reserve-sofr-effr-balance-sheet-rates-api.p.rapidapi.com",
            "/latest",
        )

    def fema_zip_housing_damage(self, zip_code: str, limit: int = 10) -> Any:
        return self.call(
            "us-fema-disasters-property-damage-flood-aid-api.p.rapidapi.com",
            "/housing-assistance",
            params={"zip_code": zip_code, "limit": limit},
        )

    def france_company_siren(self, siren_or_siret: str) -> Any:
        return self.call(
            "france-company-registry-siren-siret-directors-kyb-api.p.rapidapi.com",
            "/company",
            params={"id": siren_or_siret},
        )

    def norway_company_brreg(self, org_number: str) -> Any:
        return self.call(
            "norway-company-registry-org-number-ceo-board-kyb-api.p.rapidapi.com",
            "/company",
            params={"org_number": org_number},
        )

    def uk_house_prices_region(self, region: str = "manchester") -> Any:
        return self.call(
            "uk-land-registry-house-price-index-valuations-api.p.rapidapi.com",
            "/region-latest",
            params={"region": region},
        )


    def boc_rates_latest(self) -> Any:
        return self.call(
            "bank-of-canada-corra-policy-rate-cad-fx-cpi-api.p.rapidapi.com",
            "/latest",
        )

    def ecb_estr_latest(self, days: int = 10) -> Any:
        return self.call(
            "ecb-euro-short-term-rate-estr-yield-curve-euribor-api.p.rapidapi.com",
            "/estr",
            params={"days": days},
        )

    def solar_pv_estimate(
        self,
        lat: float,
        lng: float,
        capacity_kwp: float = 6.5,
        tilt: Optional[float] = None,
        azimuth: float = 180.0,
    ) -> Any:
        params: Dict[str, Any] = {
            "lat": lat,
            "lng": lng,
            "capacity_kwp": capacity_kwp,
            "azimuth": azimuth,
        }
        if tilt is not None:
            params["tilt"] = tilt
        return self.call(
            "solar-pv-output-rooftop-irradiance-elevation-api.p.rapidapi.com",
            "/pv-estimate",
            params=params,
        )

    def finland_company_prh(self, business_id: str) -> Any:
        return self.call(
            "finland-company-registry-y-tunnus-eu-vat-tax-kyb-api.p.rapidapi.com",
            "/company",
            params={"business_id": business_id},
        )

    def czech_company_ares(self, ico: str) -> Any:
        return self.call(
            "czech-company-registry-ares-ico-vat-board-kyb-api.p.rapidapi.com",
            "/company",
            params={"ico": ico},
        )


class ApifyScraperClient:
    """Zero-dependency client for triggering Logiover's 329+ hosted Apify scrapers."""

    def __init__(self, token: Optional[str] = None, timeout: int = 300) -> None:
        self.token = token or os.environ.get("APIFY_TOKEN", "")
        if not self.token:
            raise ValueError("Missing Apify token: pass token=... or set APIFY_TOKEN.")
        self.timeout = timeout

    def run_sync(self, actor_slug: str, run_input: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        slug = actor_slug.replace("logiover/", "").replace("logiover~", "").strip()
        qs = urllib.parse.urlencode({"token": self.token})
        url = f"https://api.apify.com/v2/acts/logiover~{slug}/run-sync-get-dataset-items?{qs}"
        data = json.dumps(run_input or {"maxItems": 30}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": f"logiover-python/{__version__}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
