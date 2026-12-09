"""Client for the Calmido phone number lookup API (https://www.calmido.com/nl-en/developers).

    from calmido import Calmido

    answer = Calmido().lookup("+31 183 554 004")   # key from CALMIDO_API_KEY
    print(answer.verdict, answer.report_count, answer.page_url)

Standard library only. Call it from your server: the key must stay secret.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional, Tuple

__version__ = "0.1.0"
__all__ = ["Calmido", "CalmidoError", "Lookup", "Number", "Business", "BusinessSource", "Usage"]

DEFAULT_BASE_URL = "https://api.calmido.com"


class CalmidoError(Exception):
    """The API refused the request: an HTTP status and the error code from the body.

    ``code`` is one of ``missing_key``, ``invalid_key``, ``invalid_number``, ``body_too_large``,
    ``rate_limited`` or ``unavailable``. ``retry_after`` is the seconds until a limit lifts, on a 429.
    A network failure is not this error: it passes through as an ``OSError`` (``urllib.error.URLError``,
    a timeout).
    """

    def __init__(self, status: int, code: str, retry_after: Optional[int] = None) -> None:
        super().__init__(f"{status} {code}" + (f", retry in {retry_after}s" if retry_after is not None else ""))
        self.status = status
        self.code = code
        self.retry_after = retry_after


@dataclass(frozen=True)
class Number:
    e164: str
    national: str
    international: str
    country: Optional[str]


@dataclass(frozen=True)
class BusinessSource:
    """Where a business name comes from. Name the source wherever you show the name (API terms, art. 5)."""

    name: str
    url: Optional[str]
    licence: Optional[str]
    licence_url: Optional[str]


@dataclass(frozen=True)
class Business:
    name: str
    sources: Tuple[BusinessSource, ...]


@dataclass(frozen=True)
class Lookup:
    """One answer. ``verdict`` is one of suspicious, safe, neutral, business, spoofed, empty, restricted, unavailable.

    ``empty`` does not mean a number is safe, and ``unavailable`` never means "no reports". Wherever you show
    a verdict, name Calmido and link ``page_url`` (API terms, art. 5).
    """

    number: Number
    verdict: str
    report_count: int
    top_category: Optional[str]
    business: Optional[Business]
    restricted: bool
    page_url: str
    summary: str


@dataclass(frozen=True)
class Usage:
    partner_id: str
    plan: str
    expires_at: Optional[datetime]
    numbers_today: int
    numbers_per_day: int
    reset_at: datetime


def _time(value: Optional[str]) -> Optional[datetime]:
    return None if value is None else datetime.fromisoformat(value.replace("Z", "+00:00"))


def _lookup(raw: dict) -> Lookup:
    business = raw["business"]
    return Lookup(
        number=Number(**{k: raw["number"][k] for k in ("e164", "national", "international", "country")}),
        verdict=raw["verdict"],
        report_count=raw["report_count"],
        top_category=raw["top_category"],
        business=None
        if business is None
        else Business(
            name=business["name"],
            sources=tuple(
                BusinessSource(s["name"], s["url"], s["licence"], s["licence_url"]) for s in business["sources"]
            ),
        ),
        restricted=raw["restricted"],
        page_url=raw["page_url"],
        summary=raw["summary"],
    )


class Calmido:
    """The REST client. ``api_key`` defaults to the ``CALMIDO_API_KEY`` environment variable.

    One number per lookup. Answers are not cached here: the API terms allow keeping one for at most
    24 hours, and a corrected or erased verdict must leave your product within that day.
    """

    def __init__(
        self, api_key: Optional[str] = None, *, base_url: str = DEFAULT_BASE_URL, timeout: float = 10.0
    ) -> None:
        self._key = api_key or os.environ.get("CALMIDO_API_KEY")
        if not self._key:
            raise ValueError("No API key: pass api_key or set CALMIDO_API_KEY (a free key: calmido.com/nl-en/developers)")
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    def lookup(self, number: str, *, country: Optional[str] = None, language: str = "en") -> Lookup:
        """Look up one number. ``country`` (NL, BE or LU) is for a number in national format;
        ``language`` (nl, en or fr) is the language of ``summary`` and of the page at ``page_url``."""
        body = {"number": number, "language": language}
        if country:
            body["country"] = country
        return _lookup(self._request("POST", "/developer/v1/lookup", body))

    def usage(self) -> Usage:
        """The key's plan and today's count. Counts only: which numbers were looked up is not stored."""
        raw = self._request("GET", "/developer/v1/partner/usage")
        return Usage(
            partner_id=raw["partner_id"],
            plan=raw["plan"],
            expires_at=_time(raw["expires_at"]),
            numbers_today=raw["numbers_today"],
            numbers_per_day=raw["numbers_per_day"],
            reset_at=_time(raw["reset_at"]),  # type: ignore[arg-type]
        )

    def _request(self, method: str, path: str, body: Optional[dict] = None) -> Any:
        request = urllib.request.Request(
            self._base_url + path,
            data=None if body is None else json.dumps(body).encode(),
            method=method,
            headers={
                "x-api-key": self._key,  # type: ignore[dict-item]
                "content-type": "application/json",
                "user-agent": f"calmido-python/{__version__}",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self._timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            retry = error.headers.get("Retry-After")
            try:
                code = json.load(error)["error"]
            except (ValueError, KeyError, TypeError):
                code = "unknown"
            raise CalmidoError(error.code, code, int(retry) if retry and retry.isdigit() else None) from None
