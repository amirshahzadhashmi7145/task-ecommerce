import os
import time
import logging
from typing import Dict, List, Optional
import requests

logger = logging.getLogger(__name__)

class CustomerAPIClient:
    def __init__(self, base_url: str, api_key: Optional[str] = None, session: Optional[requests.Session] = None):
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.session.trust_env = False
        self.session.headers.clear()
        self.session.headers.update({
            "User-Agent": "CustomerSync/1.0",
            "Accept": "application/json",
            "Connection": "close",
        })
        if api_key:
            self.session.headers["x-api-key"] = api_key

        # optional: bypass proxies that cause 401s in some networks
        os.environ.setdefault("NO_PROXY", "reqres.in")
        os.environ.setdefault("HTTPS_PROXY", "")
        os.environ.setdefault("HTTP_PROXY", "")

    def fetch_all_customers(self) -> List[Dict]:
        first = self._fetch_page(1)
        total_pages = int(first.get("total_pages", 1))
        out, seen = [], set()
        for row in first.get("data", []):
            if row["id"] not in seen:
                seen.add(row["id"]); out.append(row)
        for p in range(2, total_pages + 1):
            page = self._fetch_page(p)
            for row in page.get("data", []):
                if row["id"] not in seen:
                    seen.add(row["id"]); out.append(row)
        return out

    def _fetch_page(self, page: int) -> Dict:
        url = f"{self.base_url}/users"
        params = {"page": page}
        backoffs = [1, 2, 4]
        attempt, stripped_auth = 0, False

        while True:
            attempt += 1
            try:
                resp = self.session.get(url, params=params, timeout=10)
                if resp.status_code == 200:
                    return resp.json()
                if resp.status_code == 401 and not stripped_auth:
                    logger.warning("[401] Stripping any Authorization and retrying once…")
                    self.session.headers.pop("Authorization", None)
                    stripped_auth = True
                    continue
                if resp.status_code == 429:
                    delay = int(resp.headers.get("Retry-After", "2"))
                    logger.warning(f"[429] Rate limited page {page}. Sleeping {delay}s…")
                    time.sleep(delay); continue
                if resp.status_code in (500, 502, 503, 504):
                    if attempt <= len(backoffs):
                        delay = backoffs[attempt-1]
                        logger.warning(f"Retry #{attempt} page {page} after {resp.status_code}. {delay}s…")
                        time.sleep(delay); continue
                resp.raise_for_status()
            except requests.RequestException as e:
                if attempt <= len(backoffs):
                    delay = backoffs[attempt-1]
                    logger.warning(f"Network retry #{attempt} page {page}. {delay}s…")
                    time.sleep(delay); continue
                raise e
