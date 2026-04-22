from __future__ import annotations

import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def run(app, script, params: dict[str, str]) -> dict[str, str]:
    """
    Script entrypoint used by the script runner UI.
    """
    url = params.get("url", "").strip() or "https://httpbin.org/get"
    timeout_raw = params.get("timeout", "").strip() or "5"
    try:
        timeout = max(1.0, float(timeout_raw))
    except ValueError:
        timeout = 5.0
    app.notify(f"Calling {url} ...")
    try:
        with urlopen(url, timeout=timeout) as response:
            status = getattr(response, "status", "unknown")
            payload = response.read(2000).decode("utf-8", errors="replace")
            try:
                body_preview: dict[str, object] | list[object] | str = json.loads(payload)
            except json.JSONDecodeError:
                body_preview = payload[:500]
            return {
                "status": str(status),
                "url": url,
                "timeout": str(timeout),
                "body_preview": body_preview,
                "error": "",
            }
    except HTTPError as err:
        return {
            "status": "",
            "url": url,
            "timeout": str(timeout),
            "body_preview": "",
            "error": f"HTTP error {err.code}",
        }
    except URLError as err:
        return {
            "status": "",
            "url": url,
            "timeout": str(timeout),
            "body_preview": "",
            "error": f"URL error {err.reason}",
        }
