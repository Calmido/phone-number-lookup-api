import json
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from calmido import Calmido, CalmidoError, __version__

ANSWER = {
    "number": {"e164": "+31183554004", "national": "0183 554 004", "international": "+31 183 554 004", "country": "NL"},
    "verdict": "suspicious",
    "report_count": 59,
    "top_category": None,
    "business": None,
    "restricted": False,
    "page_url": "https://www.calmido.com/nl-en/directory/31183554004",
    "summary": "This number has been reported 59×.",
    "a_field_we_do_not_know": 1,
}
USAGE = {
    "partner_id": "my-dialer-3f9a",
    "plan": "free",
    "expires_at": None,
    "numbers_today": 7,
    "numbers_per_day": 100,
    "reset_at": "2026-10-26T00:00:00.000Z",
}


@pytest.fixture
def api():
    """A stand-in for api.calmido.com: answers what the test sets, records what it was sent."""
    seen = []
    reply = {"status": 200, "body": ANSWER, "headers": {}, "delay": 0}

    class Handler(BaseHTTPRequestHandler):
        def _answer(self):
            length = int(self.headers.get("content-length") or 0)
            seen.append({"method": self.command, "path": self.path, "headers": self.headers, "body": self.rfile.read(length)})
            time.sleep(reply["delay"])
            payload = json.dumps(reply["body"]).encode()
            self.send_response(reply["status"])
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(payload)))
            for name, value in reply["headers"].items():
                self.send_header(name, value)
            self.end_headers()
            self.wfile.write(payload)

        do_GET = do_POST = _answer

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield type("Api", (), {"url": f"http://127.0.0.1:{server.server_port}", "seen": seen, "reply": reply})
    server.shutdown()


def client(api, **kwargs):
    return Calmido("cal_secret", base_url=api.url, **kwargs)


def test_lookup_parses_the_answer_and_ignores_fields_it_does_not_know(api):
    answer = client(api).lookup("+31 183 554 004")
    assert (answer.verdict, answer.report_count, answer.restricted) == ("suspicious", 59, False)
    assert answer.number.e164 == "+31183554004" and answer.number.country == "NL"
    assert answer.page_url == "https://www.calmido.com/nl-en/directory/31183554004"
    assert answer.business is None and answer.top_category is None


def test_lookup_parses_a_business_with_its_sources(api):
    sources = [{"name": "Overture Maps", "url": "https://overturemaps.org", "licence": "CDLA-Permissive-2.0", "licence_url": None}]
    api.reply["body"] = {**ANSWER, "verdict": "business", "business": {"name": "Acme B.V.", "sources": sources}}
    business = client(api).lookup("+31 20 123 4567").business
    assert business.name == "Acme B.V."
    assert (business.sources[0].name, business.sources[0].licence, business.sources[0].licence_url) == ("Overture Maps", "CDLA-Permissive-2.0", None)


def test_the_number_goes_in_the_body_the_key_in_the_header(api):
    client(api).lookup("0183 554 004", country="nl", language="nl")
    sent = api.seen[0]
    assert (sent["method"], sent["path"]) == ("POST", "/developer/v1/lookup")
    assert json.loads(sent["body"]) == {"number": "0183 554 004", "language": "nl", "country": "nl"}
    assert "554" not in sent["path"]
    assert sent["headers"]["x-api-key"] == "cal_secret"
    assert sent["headers"]["content-type"] == "application/json"
    assert sent["headers"]["user-agent"] == f"calmido-python/{__version__}"


def test_country_is_sent_only_when_given(api):
    client(api).lookup("+31 183 554 004")
    assert json.loads(api.seen[0]["body"]) == {"number": "+31 183 554 004", "language": "en"}


@pytest.mark.parametrize(
    "status, code",
    [(400, "invalid_number"), (401, "missing_key"), (401, "invalid_key"), (413, "body_too_large")],
)
def test_a_refusal_is_an_error_with_status_and_code(api, status, code):
    api.reply.update(status=status, body={"error": code})
    with pytest.raises(CalmidoError) as raised:
        client(api).lookup("+31 183 554 004")
    assert (raised.value.status, raised.value.code, raised.value.retry_after) == (status, code, None)


def test_a_429_says_when_to_retry(api):
    api.reply.update(status=429, body={"error": "rate_limited"}, headers={"Retry-After": "3600"})
    with pytest.raises(CalmidoError) as raised:
        client(api).lookup("+31 183 554 004")
    assert (raised.value.code, raised.value.retry_after) == ("rate_limited", 3600)
    assert "retry in 3600s" in str(raised.value)


def test_a_reply_that_is_not_the_api_is_an_error_not_a_crash(api):
    api.reply.update(status=502, body="<html>bad gateway</html>")
    with pytest.raises(CalmidoError) as raised:
        client(api).lookup("+31 183 554 004")
    assert (raised.value.status, raised.value.code) == (502, "unknown")


def test_unavailable_is_an_answer_not_an_error(api):
    api.reply["body"] = {**ANSWER, "verdict": "unavailable", "report_count": 0}
    assert client(api).lookup("+31 183 554 004").verdict == "unavailable"


def test_usage(api):
    api.reply["body"] = USAGE
    usage = client(api).usage()
    assert (usage.plan, usage.numbers_today, usage.numbers_per_day, usage.expires_at) == ("free", 7, 100, None)
    assert usage.reset_at == datetime(2026, 10, 26, tzinfo=timezone.utc)
    assert (api.seen[0]["method"], api.seen[0]["path"]) == ("GET", "/developer/v1/partner/usage")


def test_a_slow_server_times_out_instead_of_hanging(api):
    api.reply["delay"] = 2
    with pytest.raises(OSError):
        client(api, timeout=0.3).lookup("+31 183 554 004")


def test_the_key_comes_from_the_environment_or_it_is_an_error(monkeypatch):
    monkeypatch.delenv("CALMIDO_API_KEY", raising=False)
    with pytest.raises(ValueError, match="CALMIDO_API_KEY"):
        Calmido()
    monkeypatch.setenv("CALMIDO_API_KEY", "cal_from_env")
    assert Calmido()._key == "cal_from_env"
