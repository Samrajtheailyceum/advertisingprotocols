"""
advertisingprotocols.com -- Flask web application.

A universal advertising protocol checker.  Serves the frontend and provides
an API for scanning domains for advertising protocol support.

Requirements: flask>=3.0  (pip install flask)
"""

from __future__ import annotations

import time
from datetime import datetime, timezone
from functools import wraps

from flask import Flask, jsonify, request, render_template, abort

from api.scanner import scan_domain, get_known_protocols

# ---------------------------------------------------------------------------
# App factory
# ---------------------------------------------------------------------------

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# ---------------------------------------------------------------------------
# Simple in-memory rate limiter (max 30 requests / minute / IP)
# ---------------------------------------------------------------------------

_rate_store: dict[str, list[float]] = {}
RATE_LIMIT = 30
RATE_WINDOW = 60  # seconds


def _check_rate_limit(ip: str) -> bool:
    """Return True if the request is allowed, False if rate-limited."""
    now = time.monotonic()
    timestamps = _rate_store.get(ip, [])
    # Prune entries older than the window
    timestamps = [t for t in timestamps if now - t < RATE_WINDOW]
    if len(timestamps) >= RATE_LIMIT:
        _rate_store[ip] = timestamps
        return False
    timestamps.append(now)
    _rate_store[ip] = timestamps
    return True


# ---------------------------------------------------------------------------
# Simple in-memory cache (domain -> (result, expiry_monotonic))
# ---------------------------------------------------------------------------

_scan_cache: dict[str, tuple[dict, float]] = {}
CACHE_TTL = 300  # 5 minutes


def _get_cached(domain: str) -> dict | None:
    entry = _scan_cache.get(domain)
    if entry is None:
        return None
    result, expiry = entry
    if time.monotonic() > expiry:
        del _scan_cache[domain]
        return None
    return result


def _set_cache(domain: str, result: dict) -> None:
    _scan_cache[domain] = (result, time.monotonic() + CACHE_TTL)


# ---------------------------------------------------------------------------
# CORS helper -- adds headers on API routes
# ---------------------------------------------------------------------------

def cors_api(fn):
    """Decorator that adds CORS headers to API responses."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        response = fn(*args, **kwargs)
        # If the view returned a tuple (body, status) or a Response object,
        # normalise to a Response so we can set headers.
        if isinstance(response, tuple):
            resp = app.make_response(response)
        else:
            resp = response
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return resp
    return wrapper


# ---------------------------------------------------------------------------
# Domain input sanitiser
# ---------------------------------------------------------------------------

def _clean_domain(raw: str | None) -> str | None:
    """Strip whitespace, remove scheme, trailing slashes.  Returns None if
    the result is empty or clearly invalid."""
    if not raw:
        return None
    domain = raw.strip()
    for prefix in ("https://", "http://", "//"):
        if domain.lower().startswith(prefix):
            domain = domain[len(prefix):]
    domain = domain.strip("/").strip()
    # Remove any path component
    domain = domain.split("/")[0]
    if not domain or "." not in domain:
        return None
    return domain


# ===================================================================== #
#  ROUTES
# ===================================================================== #

# 1. Frontend ---------------------------------------------------------------

@app.route("/")
def index():
    """Serve the main frontend page."""
    return render_template("index.html")


@app.route("/spec")
def spec():
    """Serve the adprotocols.txt specification page."""
    return render_template("spec.html")


# 2. Health check -----------------------------------------------------------

@app.route("/health")
def health():
    return jsonify({"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()})


# 3. API: scan a single domain ---------------------------------------------

@app.route("/api/scan")
@cors_api
def api_scan():
    """GET /api/scan?domain=example.com"""
    ip = request.remote_addr or "unknown"
    if not _check_rate_limit(ip):
        return jsonify({"error": "Rate limit exceeded. Max 30 requests per minute."}), 429

    domain = _clean_domain(request.args.get("domain"))
    if not domain:
        return jsonify({"error": "Missing or invalid 'domain' parameter."}), 400

    # Check cache
    cached = _get_cached(domain)
    if cached is not None:
        cached_copy = dict(cached)
        cached_copy["cached"] = True
        return jsonify(cached_copy)

    result = scan_domain(domain)
    _set_cache(domain, result)
    return jsonify(result)


# 4. API: batch scan --------------------------------------------------------

@app.route("/api/batch", methods=["GET", "POST"])
@cors_api
def api_batch():
    """POST /api/batch  body: {"domains": ["a.com", "b.com"]}

    Also accepts GET with ?domains=a.com,b.com for convenience.
    """
    ip = request.remote_addr or "unknown"
    if not _check_rate_limit(ip):
        return jsonify({"error": "Rate limit exceeded. Max 30 requests per minute."}), 429

    domains: list[str] = []

    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        raw_list = data.get("domains", [])
        if isinstance(raw_list, list):
            domains = raw_list
    else:
        raw = request.args.get("domains", "")
        if raw:
            domains = [d.strip() for d in raw.split(",") if d.strip()]

    # Validate & clean
    cleaned: list[str] = []
    for d in domains:
        c = _clean_domain(d)
        if c:
            cleaned.append(c)

    if not cleaned:
        return jsonify({"error": "No valid domains provided."}), 400

    # Cap at 10 domains per batch
    if len(cleaned) > 10:
        return jsonify({"error": "Maximum 10 domains per batch request."}), 400

    results: list[dict] = []
    for domain in cleaned:
        cached = _get_cached(domain)
        if cached is not None:
            cached_copy = dict(cached)
            cached_copy["cached"] = True
            results.append(cached_copy)
        else:
            result = scan_domain(domain)
            _set_cache(domain, result)
            results.append(result)

    return jsonify({"domains": cleaned, "results": results, "count": len(results)})


# 5. API: list known protocols ----------------------------------------------

@app.route("/api/protocols")
@cors_api
def api_protocols():
    """GET /api/protocols -- list all known advertising protocols."""
    protocols = get_known_protocols()
    return jsonify({"protocols": protocols, "count": len(protocols)})


# 6. Handle OPTIONS preflight for CORS --------------------------------------

@app.route("/api/<path:path>", methods=["OPTIONS"])
def api_options(path):
    resp = app.make_response("")
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Max-Age"] = "86400"
    return resp


# ---------------------------------------------------------------------------
# Run directly
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
