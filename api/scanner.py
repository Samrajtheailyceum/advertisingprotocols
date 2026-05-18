"""
Core scanning logic for advertisingprotocols.com.

Checks domains for advertising protocol support by inspecting well-known
files (adprotocols.txt, adprotocols.json, ads.txt, sellers.json, etc.).

from __future__ import annotations is used for Python 3.9 compatibility.

Uses only the standard library (urllib) for HTTP requests.
"""

from __future__ import annotations

import json
import ssl
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from typing import Optional


# ---------------------------------------------------------------------------
# Known protocols registry
# ---------------------------------------------------------------------------

KNOWN_PROTOCOLS: list[dict] = [
    {
        "id": "adcp",
        "name": "Ad Context Protocol (ADCP)",
        "maintainer": "AgenticAdvertising.org",
        "description": "Open standard for agentic advertising workflows \u2014 discovery, buying, creative, governance.",
        "url": "https://docs.adcontextprotocol.org/",
    },
    {
        "id": "aamp",
        "name": "Agentic Advertising Management Protocols (AAMP)",
        "maintainer": "IAB Tech Lab",
        "description": "Three-pillar framework: Agentic Foundations, Agentic Protocols, Trust and Transparency.",
        "url": "https://iabtechlab.com/standards/aamp-agentic-advertising-management-protocols/",
    },
    {
        "id": "artf",
        "name": "Agentic Real Time Framework (ARTF)",
        "maintainer": "IAB Tech Lab",
        "description": "Container-based low-latency architecture for real-time bidding with agents.",
        "url": "https://iabtechlab.com/press-releases/iab-tech-lab-announces-agentic-rtb-framework-artf-v1-0-for-public-comment/",
    },
    {
        "id": "openrtb",
        "name": "OpenRTB",
        "maintainer": "IAB Tech Lab",
        "description": "Real-time bidding protocol for programmatic advertising.",
        "url": "https://iabtechlab.com/standards/openrtb/",
    },
    {
        "id": "opendirect",
        "name": "OpenDirect",
        "maintainer": "IAB Tech Lab",
        "description": "API for direct-sold advertising inventory.",
        "url": "https://iabtechlab.com/standards/opendirect/",
    },
    {
        "id": "deals_api",
        "name": "Deals API",
        "maintainer": "IAB Tech Lab",
        "description": "Programmatic deals management.",
        "url": "https://iabtechlab.com/standards/",
    },
    {
        "id": "adcom",
        "name": "AdCOM",
        "maintainer": "IAB Tech Lab",
        "description": "Advertising common object model.",
        "url": "https://iabtechlab.com/standards/",
    },
    {
        "id": "vast",
        "name": "VAST",
        "maintainer": "IAB Tech Lab",
        "description": "Video ad serving template.",
        "url": "https://iabtechlab.com/standards/vast/",
    },
    {
        "id": "ads_txt",
        "name": "ads.txt",
        "maintainer": "IAB Tech Lab",
        "description": "Authorized digital sellers declaration.",
        "url": "https://iabtechlab.com/ads-txt/",
    },
    {
        "id": "sellers_json",
        "name": "sellers.json",
        "maintainer": "IAB Tech Lab",
        "description": "Seller identity and transparency.",
        "url": "https://iabtechlab.com/sellers-json/",
    },
    {
        "id": "mcp",
        "name": "Model Context Protocol (MCP)",
        "maintainer": "Anthropic",
        "description": "Agent-to-tool communication protocol.",
        "url": "https://modelcontextprotocol.io/",
    },
    {
        "id": "a2a",
        "name": "Agent-to-Agent (A2A)",
        "maintainer": "Google",
        "description": "Agent-to-agent communication protocol.",
        "url": "https://google.github.io/A2A/",
    },
    {
        "id": "openadtrace",
        "name": "OpenAdTrace",
        "maintainer": "advertisingprotocols.com",
        "description": "Open audit trail for agentic advertising.",
        "url": "https://github.com/open-ad-trace/open-ad-trace",
    },
]


# ---------------------------------------------------------------------------
# Low-level HTTP helper
# ---------------------------------------------------------------------------

def check_url(url: str, timeout: int = 5) -> dict:
    """Check whether a URL is reachable and return its contents.

    Returns:
        {
            "found": bool,
            "content": str | None,
            "status_code": int | None,
            "error": str | None,
        }
    """
    # Build an SSL context that still validates certs but works broadly.
    ctx = ssl.create_default_context()

    req = urllib.request.Request(url, headers={
        "User-Agent": "AdvertisingProtocols-Scanner/1.0 (+https://advertisingprotocols.com)",
        "Accept": "text/plain, application/json, */*",
    })

    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            status_code = resp.status
            body = resp.read(1_048_576)  # cap at 1 MB
            charset = resp.headers.get_content_charset() or "utf-8"
            content = body.decode(charset, errors="replace")
            return {
                "found": 200 <= status_code < 400,
                "content": content,
                "status_code": status_code,
                "error": None,
            }
    except urllib.error.HTTPError as exc:
        return {
            "found": False,
            "content": None,
            "status_code": exc.code,
            "error": f"HTTP {exc.code}",
        }
    except urllib.error.URLError as exc:
        reason = str(exc.reason) if exc.reason else str(exc)
        return {
            "found": False,
            "content": None,
            "status_code": None,
            "error": reason,
        }
    except (TimeoutError, OSError) as exc:
        return {
            "found": False,
            "content": None,
            "status_code": None,
            "error": str(exc),
        }


# ---------------------------------------------------------------------------
# Parsers
# ---------------------------------------------------------------------------

def parse_adprotocols_txt(content: str) -> dict:
    """Parse the adprotocols.txt format.

    Header fields (key=value):
        entity, type, domain, seller_id

    Protocol declaration lines (CSV):
        protocol, version, role, endpoint, status

    Lines starting with ``#`` are comments and are skipped.

    Returns:
        {
            "entity_name": str | None,
            "entity_type": str | None,
            "entity_domain": str | None,
            "seller_id": str | None,
            "protocols": [
                {"protocol": ..., "version": ..., "role": ..., "endpoint": ..., "status": ...}
            ],
        }
    """
    result: dict = {
        "entity_name": None,
        "entity_type": None,
        "entity_domain": None,
        "seller_id": None,
        "protocols": [],
    }

    if not content:
        return result

    header_map = {
        "entity": "entity_name",
        "type": "entity_type",
        "domain": "entity_domain",
        "seller_id": "seller_id",
    }

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        # Try header field first (key=value)
        if "=" in line and "," not in line.split("=", 1)[0]:
            key, _, value = line.partition("=")
            key = key.strip().lower()
            value = value.strip()
            if key in header_map:
                result[header_map[key]] = value
                continue

        # Otherwise treat as protocol declaration (CSV)
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 2:
            protocol_entry: dict = {
                "protocol": parts[0] if len(parts) > 0 else None,
                "version": parts[1] if len(parts) > 1 else None,
                "role": parts[2] if len(parts) > 2 else None,
                "endpoint": parts[3] if len(parts) > 3 else None,
                "status": parts[4] if len(parts) > 4 else "active",
            }
            result["protocols"].append(protocol_entry)

    return result


def parse_adprotocols_json(content: str) -> dict:
    """Parse the adprotocols.json format.

    Expected top-level keys:
        entity, type, domain, seller_id, protocols

    Returns the same shape as ``parse_adprotocols_txt``.
    """
    result: dict = {
        "entity_name": None,
        "entity_type": None,
        "entity_domain": None,
        "seller_id": None,
        "protocols": [],
    }

    if not content:
        return result

    try:
        data = json.loads(content)
    except (json.JSONDecodeError, ValueError):
        return result

    if not isinstance(data, dict):
        return result

    result["entity_name"] = data.get("entity") or data.get("entity_name")
    result["entity_type"] = data.get("type") or data.get("entity_type")
    result["entity_domain"] = data.get("domain") or data.get("entity_domain")
    result["seller_id"] = data.get("seller_id")

    raw_protocols = data.get("protocols", [])
    if isinstance(raw_protocols, list):
        for entry in raw_protocols:
            if isinstance(entry, dict):
                result["protocols"].append({
                    "protocol": entry.get("protocol"),
                    "version": entry.get("version"),
                    "role": entry.get("role"),
                    "endpoint": entry.get("endpoint"),
                    "status": entry.get("status", "active"),
                })

    return result


# ---------------------------------------------------------------------------
# Individual file checks
# ---------------------------------------------------------------------------

def check_ads_txt(domain: str, timeout: int = 5) -> dict:
    """Check for /ads.txt and count non-comment, non-empty lines."""
    url = f"https://{domain}/ads.txt"
    resp = check_url(url, timeout=timeout)
    info: dict = {"found": resp["found"], "url": url}
    if resp["found"] and resp["content"]:
        lines = [
            ln for ln in resp["content"].splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        ]
        info["lines"] = len(lines)
    return info


def check_sellers_json(domain: str, timeout: int = 5) -> dict:
    """Check for /sellers.json and count sellers entries."""
    url = f"https://{domain}/sellers.json"
    resp = check_url(url, timeout=timeout)
    info: dict = {"found": resp["found"], "url": url}
    if resp["found"] and resp["content"]:
        try:
            data = json.loads(resp["content"])
            sellers = data.get("sellers", [])
            if isinstance(sellers, list):
                info["sellers"] = len(sellers)
        except (json.JSONDecodeError, ValueError):
            pass
    return info


def check_app_ads_txt(domain: str, timeout: int = 5) -> dict:
    """Check for /app-ads.txt existence."""
    url = f"https://{domain}/app-ads.txt"
    resp = check_url(url, timeout=timeout)
    return {"found": resp["found"], "url": url}


def check_adagents_json(domain: str, timeout: int = 5) -> dict:
    """Check for /.well-known/adagents.json (ADCP discovery)."""
    url = f"https://{domain}/.well-known/adagents.json"
    resp = check_url(url, timeout=timeout)
    return {"found": resp["found"], "url": url}


# ---------------------------------------------------------------------------
# Main scan orchestrator
# ---------------------------------------------------------------------------

def scan_domain(domain: str, timeout: int = 5) -> dict:
    """Perform a full advertising-protocol scan on *domain*.

    Returns a result dict suitable for JSON serialisation.
    """
    start = time.monotonic()

    # -- 1. Try adprotocols.txt -----------------------------------------------
    txt_url = f"https://{domain}/.well-known/adprotocols.txt"
    txt_resp = check_url(txt_url, timeout=timeout)
    txt_check: dict = {"found": txt_resp["found"], "url": txt_url}

    # -- 2. Try adprotocols.json ----------------------------------------------
    json_url = f"https://{domain}/.well-known/adprotocols.json"
    json_resp = check_url(json_url, timeout=timeout)
    json_check: dict = {"found": json_resp["found"], "url": json_url}

    # -- 3. Parse whichever source was found ----------------------------------
    parsed: dict = {
        "entity_name": None,
        "entity_type": None,
        "entity_domain": None,
        "seller_id": None,
        "protocols": [],
    }
    source: Optional[str] = None

    if txt_resp["found"] and txt_resp["content"]:
        parsed = parse_adprotocols_txt(txt_resp["content"])
        source = "txt"
    elif json_resp["found"] and json_resp["content"]:
        parsed = parse_adprotocols_json(json_resp["content"])
        source = "json"

    # -- 4. Supplementary checks ----------------------------------------------
    ads_txt_info = check_ads_txt(domain, timeout=timeout)
    sellers_json_info = check_sellers_json(domain, timeout=timeout)
    app_ads_txt_info = check_app_ads_txt(domain, timeout=timeout)
    adagents_info = check_adagents_json(domain, timeout=timeout)

    # -- 5. Determine overall reachability ------------------------------------
    reachable = any([
        txt_resp["found"],
        json_resp["found"],
        ads_txt_info["found"],
        sellers_json_info["found"],
        app_ads_txt_info["found"],
        adagents_info["found"],
    ])

    # If none of the ad-specific files were found, do a basic domain check
    if not reachable:
        probe = check_url(f"https://{domain}/", timeout=timeout)
        reachable = probe["found"]

    elapsed_ms = round((time.monotonic() - start) * 1000)

    return {
        "domain": domain,
        "entity_name": parsed.get("entity_name"),
        "entity_type": parsed.get("entity_type"),
        "seller_id": parsed.get("seller_id"),
        "reachable": reachable,
        "source": source,
        "protocols": parsed.get("protocols", []),
        "checks": {
            "adprotocols_txt": txt_check,
            "adprotocols_json": json_check,
            "ads_txt": ads_txt_info,
            "sellers_json": sellers_json_info,
            "app_ads_txt": app_ads_txt_info,
            "adagents_json": adagents_info,
        },
        "scan_time_ms": elapsed_ms,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def get_known_protocols() -> list[dict]:
    """Return a copy of the known protocols registry."""
    return list(KNOWN_PROTOCOLS)
