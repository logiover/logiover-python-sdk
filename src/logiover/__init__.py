"""Official Python client SDK for Logiover REST APIs & Apify Cloud Scrapers."""

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

__version__ = "1.0.0"
__all__ = ["RapidApiClient", "ApifyScraperClient"]


class RapidApiClient:
    """Zero-dependency client for Logiover's 73+ edge REST APIs on RapidAPI."""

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
            "/convert",
            params={"url": url},
        )

    def youtube_transcript(self, video_id_or_url: str) -> Any:
        return self.call(
            "youtube-transcript-chapters-video-data.p.rapidapi.com",
            "/transcript",
            params={"video": video_id_or_url},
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
