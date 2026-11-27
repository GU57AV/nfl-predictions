"""Tiny stdlib HTTP helper: JSON GET with gzip and retry/backoff."""
import gzip
import json
import time
import urllib.error
import urllib.request

UA = "nfl-predictions/0.1 (research script; read-only)"
RETRY_CODES = {429, 500, 502, 503, 504}


def get_json(url: str, retries: int = 4, timeout: int = 30, body=None):
    """GET (or POST when body is given, sent as JSON) and decode the JSON reply."""
    last = None
    for attempt in range(retries):
        headers = {
            "User-Agent": UA,
            "Accept": "application/json",
            # Polymarket serves /events pages above limit=50 only gzipped.
            "Accept-Encoding": "gzip",
        }
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    data = gzip.decompress(data)
                return json.loads(data)
        except urllib.error.HTTPError as e:
            last = e
            if e.code not in RETRY_CODES:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
        time.sleep(1.5 * 2 ** attempt)
    raise last


def post_text(url: str, text: str, title: str = "", timeout: int = 15):
    headers = {"User-Agent": UA}
    if title:
        headers["Title"] = title
    req = urllib.request.Request(url, data=text.encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status
