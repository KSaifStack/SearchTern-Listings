import html
import os
import random
import re
import threading
import time
import urllib.parse
from collections import defaultdict
from contextlib import contextmanager
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from time import sleep as _pace_sleep

import http_cache
import requests
from requests.adapters import HTTPAdapter

GITHUB_FILE_SIZE_LIMIT = 450_000
SIZE_BUFFER = 8_000

SESSION = requests.Session()
SESSION.mount("https://", HTTPAdapter(pool_connections=32, pool_maxsize=32))
SESSION.mount("http://", HTTPAdapter(pool_connections=32, pool_maxsize=32))

# Per-provider pacing. The probe runs 12 workers over 4,000 boards, and most of
# them sit on a handful of shared API hosts: 235 Lever boards all hit
# api.lever.co, 88 Recruitee tenants share one backend (429 clusters), 768
# Greenhouse boards share boards-api.greenhouse.io. Firing 12 at once is what
# produced the Lever timeouts and Recruitee 429 storms. Workday is absent on
# purpose — each tenant has its own pod, so per-host pacing there would only
# serialise 1,000 unrelated boards.
SHARED_API_DOMAINS = (
    "lever.co", "recruitee.com", "greenhouse.io", "ashbyhq.com",
    "smartrecruiters.com", "breezy.hr", "teamtailor.com", "pinpointhq.com",
    "personio.com", "eightfold.ai", "workable.com", "rippling.com",
    "jobvite.com", "icims.com", "successfactors.com",
)
HOST_CONCURRENCY = int(os.environ.get("SEARCHTERN_HOST_CONCURRENCY", "4"))

_HOST_SLOTS = defaultdict(lambda: threading.BoundedSemaphore(HOST_CONCURRENCY))
_HOST_LOCKS = defaultdict(threading.Lock)
_HOST_COOLDOWN = {}  # provider key -> monotonic time before which to stay quiet


def _provider_key(url):
    """Throttling bucket for ``url``: the shared API domain, else its host."""
    try:
        host = (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return str(url)
    for domain in SHARED_API_DOMAINS:
        if host == domain or host.endswith("." + domain):
            return domain
    return host or str(url)


@contextmanager
def _host_slot(url):
    """Cap concurrent requests per provider bucket, honouring 429 cooldowns."""
    key = _provider_key(url)
    with _HOST_LOCKS[key]:
        deadline = _HOST_COOLDOWN.get(key, 0.0)
    wait = deadline - time.monotonic()
    if wait > 0:
        _pace_sleep(min(wait, 30))
    with _HOST_SLOTS[key]:
        yield


def _cool_down(url, seconds):
    """Make every worker on this provider pause: one 429 means the whole host."""
    key = _provider_key(url)
    deadline = time.monotonic() + min(seconds, 30)
    with _HOST_LOCKS[key]:
        _HOST_COOLDOWN[key] = max(_HOST_COOLDOWN.get(key, 0.0), deadline)


def http_get(url, timeout=30, retries=3, headers=None, stream=False, cache=True):
    """GET with exponential backoff + jitter, honoring Retry-After on 429/503.

    Conditional by default: when a previous response carried an ETag or
    Last-Modified, the request sends it and a 304 replays the stored body as a
    200 (http_cache), so an unchanged board costs a round trip and no payload.

    Returns the last response, or None if all retries were exhausted.
    """
    conditional = http_cache.validators(url) if cache else {}
    if conditional:
        headers = {**(headers or {}), **conditional}
    for attempt in range(retries):
        try:
            with _host_slot(url):
                resp = SESSION.get(url, timeout=timeout, headers=headers, stream=stream)
        except requests.RequestException as e:
            print(f"  Request error {url}: {e}")
            if attempt + 1 < retries:
                time.sleep(min(60, (2 ** (attempt + 1)) + random.uniform(0, 1)))
            continue
        if resp.status_code == 304 and conditional:
            replayed = http_cache.replay(url)
            if replayed is not None:
                resp.close()
                return replayed
            # Stale cache entry with no body: fetch it unconditionally.
            headers = {k: v for k, v in (headers or {}).items()
                       if k.lower() not in ("if-none-match", "if-modified-since")}
            conditional = {}
            continue
        if resp.status_code == 200:
            if cache:
                http_cache.store(url, resp)
            return resp
        if resp.status_code in (429, 503):
            wait = min(60, (2 ** attempt) + random.uniform(0, 1))
            retry_after = resp.headers.get("Retry-After", "")
            try:
                delay = float(retry_after)
            except (ValueError, TypeError):
                try:
                    retry_date = parsedate_to_datetime(retry_after)
                    delay = (retry_date - datetime.now(UTC)).total_seconds()
                except (ValueError, TypeError, OverflowError):
                    delay = 0
            if delay > 60:
                print(f"  HTTP {resp.status_code} {url}: Retry-After too long, giving up")
                return resp
            wait = max(wait, delay)
            _cool_down(url, wait)
            print(f"  HTTP {resp.status_code} {url}: backing off {wait:.0f}s")
            resp.close()
            if attempt + 1 < retries:
                time.sleep(wait)
            continue
        print(f"  HTTP {resp.status_code} for {url}")
        return resp
    return None


def http_post(url, payload=None, timeout=15, headers=None):
    return SESSION.post(url, json=payload, timeout=timeout, headers=headers)


INACTIVE_THRESHOLD_DAYS = 60

# Base GitHub URL for nav links
BASE_URL = "https://github.com/KSaifStack/SearchTern-Listings/blob/main/"

APPLY_BUTTON = "https://i.imgur.com/fbjwDvo.png"

MAX_COMPANY_LEN = 20
MAX_ROLE_LEN = 48

BLOCKED_COMPANIES: set[str] = {
    "aoglobelife",
    "aoglobelifebrittmarieyarian",
    "aoglobelifesholaadebayo",
    "americanincomelif",
    "aoglobelifebrittm",
    "destinationknot",
    "themcquadeorganiz",
    "globelifeaillisar",
    "securitycareers aus",
    "aerotek",
    "carvana",
    "gigrichmond",
    "thesemleragency",
    "startup aus",
    "mrappleinternalonly",
    "stafffinancialgroup",
    "keenfinity",
    # Retail / food / quick-service chains — not tech employers. Normalized
    # (clean_company_name) forms, so exact-string blocking matches.
    "mcdonalds", "mcdonald s", "kfc", "pizza hut", "taco bell",
    "burger king", "wendy s", "subway", "chipotle", "panda express",
    "dunkin donuts", "starbucks", "dutch bros", "domino s", "papa johns",
    "jimmy johns", "target", "walmart", "wal mart", "costco",
    "kroger", "safeway", "albertsons", "whole foods", "trader joe s",
    "home depot", "lowe s", "best buy", "macy s", "nordstrom",
    "old navy", "petco", "petsmart",
    # Hospital / health systems — clinical roles, not internships.
    "kaiser permanente", "providence health", "hca healthcare",
    "adventhealth", "commonspirit", "johns hopkins", "ascension",
    # Parcel / freight logistics.
    "dhl", "fedex", "ups",
}
NORMALIZED_BLOCKED_COMPANIES = {name.strip().lower() for name in BLOCKED_COMPANIES}

# Third-party job-search portals (not a company ATS) — no stable job page, drop.
# Matched on the brand label so regional variants (adzuna.com.au, ...) also drop.
AGGREGATOR_BRANDS = {
    "adzuna",
    "whatjobs",
    "himalayas",
    "4dayweek",
    "governmentjobs",
    "wellfound",
    "weworkremotely",
    "comeet",
    "comparably",
    "sequoia-connect",
    "welcometothejungle",
    "remoteok",
    "builtin",
    "dice",
    "glassdoor",
    "indeed",
    "ziprecruiter",
    "monster",
    "simplyhired",
    "levelsfyi",
    "jooble",
    "jobrapido",
    "lensa",
    "snagajob",
    "linkedin",
    "jobright",
    "themuse",
    "vansh",
    "simplify",
    "echojobs",
}

_TRACKING_RE = re.compile(r"[?&](?:utm_\w+|ref)=[^&#]*")

_ORACLE_SEARCH_RE = re.compile(
    r"^https?://([^/?]+)/\?.*mode=jobs.*?site_number=([^#&]+)#([^#]+)$"
)

_ZAPPLY_SHORT_RE = re.compile(r"^https?://zapply\.jobs/l/d/(.+)$", re.IGNORECASE)
_UUID_RE = re.compile(
    r"(?<=-)[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)


def _rebuild_zapply_job_url(link: str) -> str:
    """Decode a zapply.jobs tracker short link back into the real ATS job URL.

    Every `zapply.jobs/l/d/<kind>-<company>-<id>` link redirects to the generic
    zapply.jobs/jobs/ page (a dead end — not the specific posting), so there is
    no working link to keep as-is. The short code embeds the ATS type, company
    slug, and job id; we rebuild the canonical URL for the reliable patterns and
    return "" for anything else so those listings get dropped.
    """
    m = _ZAPPLY_SHORT_RE.match(link)
    if not m:
        return ""
    code = m.group(1).split("?", 1)[0]  # drop tracking query
    kind, _, payload = code.partition("-")
    kind = kind.lower()
    if not payload:
        return ""

    if kind in ("sr", "greenhouse"):  # numeric req id is the last token
        company, _, job_id = payload.rpartition("-")
        if company and job_id.isdigit():
            if kind == "sr":
                return f"https://jobs.smartrecruiters.com/{company}/{job_id}"
            return f"https://boards.greenhouse.io/{company}/jobs/{job_id}"
    elif kind in ("ashby", "lever"):  # trailing UUID (which itself contains hyphens)
        m = _UUID_RE.search(payload)
        if m and m.start() > 0:
            company = payload[: m.start() - 1]
            job_id = m.group(0)
            if kind == "ashby":
                return f"https://jobs.ashbyhq.com/{company}/{job_id}"
            return f"https://jobs.lever.co/{company}/{job_id}"
    return ""


def _is_aggregator(link: str) -> bool:
    try:
        host = link.split("/")[2].lower()
    except IndexError:
        return False
    labels = host.split(".")
    return any(label in AGGREGATOR_BRANDS for label in labels)


def _rebuild_oracle_job_url(link: str) -> str:
    """Convert Oracle Cloud search-page links into the direct job URL:
    /?keyword=&mode=jobs&...&site_number=CX_1#301904  ->  /hcmUI/.../sites/CX_1/job/301904"""
    m = _ORACLE_SEARCH_RE.match(link)
    if not m:
        return link
    host, site, job_id = m.groups()
    return f"https://{host}/hcmUI/CandidateExperience/en/sites/{site}/job/{job_id}"


def _strip_tracking(link: str) -> str:
    cleaned = _TRACKING_RE.sub("", link)
    cleaned = re.sub(r"[?&]$", "", cleaned)
    return cleaned


def clean_link(link) -> str:
    """Normalize a job URL for display: repair Oracle search-page links,
    upgrade http->https, drop tracking params, and reject aggregator portals."""
    if not link:
        return ""
    link = str(link).strip()
    if link.startswith("http://"):
        link = "https://" + link[len("http://"):]
    if not link.startswith("https://"):
        return ""
    try:
        host = link.split("/")[2].lower()
    except IndexError:
        host = ""
    if "zapply.jobs" in host:
        return _rebuild_zapply_job_url(link)
    link = _rebuild_oracle_job_url(link)
    link = _strip_tracking(link)
    if _is_aggregator(link):
        return ""
    return link


def is_oracle_cloud_url(company: str) -> bool:
    """Detect Oracle Cloud ATS URLs masquerading as company names."""
    normalized = company.strip().lower()
    return (
        ".fa." in normalized and "oracl" in normalized
        or normalized.endswith(".oraclecloud.com")
        or "fa-" in normalized and "saasfaprod" in normalized
    )


def is_careers_portal_url(company: str) -> bool:
    """Detect careers portal URLs masquerading as company names."""
    normalized = company.strip().lower()
    return "careers." in normalized and re.search(r"\.\w{2,}(?:\.\w{2,})?$", normalized) is not None


def canonical_url(u):
    """Stable posting URL, preserving query parameters that may identify a job."""
    try:
        p = urllib.parse.urlsplit(str(u).strip())
        if p.scheme not in ("http", "https") or not p.netloc:
            return ""
        host = p.netloc.lower().removeprefix("www.")
        path = p.path.rstrip("/")
        if host == "apply.workable.com":
            path = re.sub(r"/apply$", "", path, flags=re.IGNORECASE)
        if re.search(r"\.wd\d+\.myworkdayjobs\.com$", host):
            path = re.sub(r"^/[a-z]{2}-[a-z]{2}(?=/)", "", path, flags=re.IGNORECASE).lower()
        query = sorted((key, value) for key, value in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
                       if not key.lower().startswith("utm_") and key.lower() not in {"ref", "source", "in_iframe"})
        suffix = urllib.parse.urlencode(query)
        return host + path + ("?" + suffix if suffix else "")
    except (ValueError, TypeError):
        return ""


FAANG_PLUS: set[str] = {
    "airbnb", "adobe", "amazon", "amd", "anthropic", "apple",
    "asana", "atlassian", "bytedance", "cloudflare", "coinbase",
    "crowdstrike", "databricks", "datadog", "doordash", "dropbox",
    "duolingo", "figma", "google", "ibm", "instacart", "intel",
    "linkedin", "lyft", "meta", "microsoft", "netflix", "notion",
    "nvidia", "openai", "oracle", "palantir", "paypal", "perplexity",
    "pinterest", "ramp", "reddit", "rippling", "robinhood", "roblox",
    "salesforce", "samsara", "servicenow", "shopify", "slack", "snap",
    "snapchat", "spacex", "splunk", "snowflake", "stripe", "square",
    "tesla", "tinder", "tiktok", "uber", "visa", "waymo", "x",
}

COUNTRY_NAMES = {
    "US": "🇺🇸 United States",
    "CA": "🇨🇦 Canada",
    "GB": "🇬🇧 United Kingdom",
    "AU": "🇦🇺 Australia",
    "NZ": "🇳🇿 New Zealand",
    "IE": "🇮🇪 Ireland",
    "SG": "🇸🇬 Singapore",
    "IN": "🇮🇳 India",
    "DE": "🇩🇪 Germany",
    "NL": "🇳🇱 Netherlands",
    "FR": "🇫🇷 France",
    "JP": "🇯🇵 Japan",
    "BR": "🇧🇷 Brazil",
    "MX": "🇲🇽 Mexico",
    "CH": "🇨🇭 Switzerland",
    "AT": "🇦🇹 Austria",
    "BE": "🇧🇪 Belgium",
    "SE": "🇸🇪 Sweden",
    "ES": "🇪🇸 Spain",
    "LU": "🇱🇺 Luxembourg",
    "IT": "🇮🇹 Italy",
    "PL": "🇵🇱 Poland",
    "NO": "🇳🇴 Norway",
    "DK": "🇩🇰 Denmark",
    "FI": "🇫🇮 Finland",
    "MT": "🇲🇹 Malta",
    "PT": "🇵🇹 Portugal",
    "CZ": "🇨🇿 Czech Republic",
    "CY": "🇨🇾 Cyprus",
    "RO": "🇷🇴 Romania",
}

COUNTRY_CODE_TO_NAME = {k: v.split()[-1] for k, v in COUNTRY_NAMES.items()}
COUNTRY_CODE_TO_NAME.update({
    "MY": "Malaysia", "VN": "Vietnam", "PH": "Philippines",
    "CN": "China", "TH": "Thailand", "ID": "Indonesia",
    "SA": "Saudi Arabia", "AE": "UAE", "EG": "Egypt",
    "HK": "Hong Kong", "CO": "Colombia", "EC": "Ecuador",
    "MM": "Myanmar", "RS": "Serbia", "CR": "Costa Rica",
    "GH": "Ghana", "UA": "Ukraine", "GE": "Georgia",
    "TW": "Taiwan", "KE": "Kenya", "NG": "Nigeria",
    "ZA": "South Africa", "CL": "Chile", "PE": "Peru",
    "AR": "Argentina", "IS": "Iceland", "GR": "Greece",
    "SI": "Slovenia", "LT": "Lithuania", "LV": "Latvia",
    "EE": "Estonia", "RU": "Russia", "TR": "Turkey",
    "IL": "Israel", "PK": "Pakistan", "BD": "Bangladesh",
    "LK": "Sri Lanka", "NP": "Nepal", "KR": "South Korea",
})

US_STATES = {
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY",
    "DC", "AS", "GU", "MP", "PR", "VI",
}

CANADA_PROVINCES = {"AB", "BC", "MB", "NB", "NL", "NS", "NT", "NU", "ON", "PE", "QC", "SK", "YT"}

CANONICAL_DOMAIN_MAP: dict[str, str] = {
    "baesystems": "BAE Systems",
    "marsh": "Marsh",
    "cencora": "Cencora",
    "geaerospace": "GE Aerospace",
    "ascension": "Ascension",
}


def clean_company_name(company: str) -> str:
    """Normalize company values that are domains or noisy tokens."""
    if not company:
        return ""
    name = html.unescape(str(company)).strip()
    if not name:
        return ""

    name = re.sub(r"https?://\S+", " ", name, flags=re.IGNORECASE).strip()
    name = re.split(r"\s+https\s+", name, flags=re.IGNORECASE)[0].strip()
    if not name:
        return ""

    lower = name.lower()

    if is_oracle_cloud_url(lower):
        return "Oracle Cloud"

    if is_careers_portal_url(lower):
        m = re.search(r"careers\.([a-z0-9-]+)", lower)
        if m:
            sld = m.group(1)
            if sld in CANONICAL_DOMAIN_MAP:
                return CANONICAL_DOMAIN_MAP[sld]
            s = re.sub(r"[-_0-9]+", " ", sld).strip()
            return " ".join(w.capitalize() for w in s.split())

    if "." in lower and " " not in lower:
        m = re.search(r"(?:^(?:www|jobs|careers|apply)\.)?([a-z0-9-]+)(?:\.[a-z0-9-]+)+$", lower)
        if m:
            sld = m.group(1)
            if sld in CANONICAL_DOMAIN_MAP:
                return CANONICAL_DOMAIN_MAP[sld]
            s = re.sub(r"[-_0-9]+", " ", sld).strip()
            return " ".join(w.capitalize() for w in s.split())

    cleaned = re.sub(r"(?:careers|jobs|portal|apply|recruitment|ats|jobsat)$", "", lower)
    cleaned = re.sub(r"\d+$", "", cleaned)
    cleaned = re.sub(r"[^a-z0-9]+", " ", cleaned).strip()
    if not cleaned:
        return ""

    if cleaned.isupper() or (len(cleaned) <= 4 and cleaned.isalpha()):
        return cleaned.upper()

    return " ".join(w.capitalize() for w in cleaned.split())


def is_english(text: str) -> bool:
    """Return False if text contains non-ASCII characters (catches foreign listings)."""
    try:
        text.encode("ascii")
        return True
    except UnicodeEncodeError:
        return False


def truncate(text: str, max_len: int) -> str:
    """Truncate text to max_len characters."""
    text = text.strip()
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text


def normalize_company(company: str) -> str:
    """Normalize company names so blocking works consistently."""
    return str(company).strip().lower()


def days_display(date_str) -> str:
    """Convert ISO timestamp to human-readable age string."""
    try:
        posted = datetime.fromisoformat(str(date_str).replace("Z", "+00:00"))
        if posted.tzinfo is None:
            posted = posted.replace(tzinfo=UTC)
        days = max((datetime.now(UTC) - posted).days, 0)
        if days == 0:
            return "Today"
        if days > 30:
            return f"{days // 30}mo"
        return f"{days}d"
    except Exception:
        return str(date_str)


def clean_location(loc: str) -> str:
    """Remove UNAVAILABLE parts and expand lowercase country codes in location strings."""
    if not loc or str(loc) == "nan":
        return "N/A"
    parts = [p.strip() for p in str(loc).split(",")]
    parts = [p for p in parts if p]
    if not parts:
        return "N/A"
    if all(p.upper() == "UNAVAILABLE" for p in parts):
        return "N/A"
    filtered = [p for p in parts if p.upper() != "UNAVAILABLE"]
    if not filtered:
        return "N/A"
    result = []
    for i, p in enumerate(filtered):
        upper = p.upper()
        is_last = (i == len(filtered) - 1)
        if len(p) == 2 and p.isalpha():
            if upper in US_STATES:
                result.append(upper)
                continue
            if upper in CANADA_PROVINCES:
                result.append(upper)
                continue
            if p == p.lower() and upper in COUNTRY_CODE_TO_NAME and is_last:
                result.append(COUNTRY_CODE_TO_NAME[upper])
                continue
            if p == upper and upper in COUNTRY_CODE_TO_NAME and is_last and upper not in US_STATES:
                result.append(COUNTRY_CODE_TO_NAME[upper])
                continue
        result.append(p)
    return ", ".join(result)


def format_location(location) -> str:
    """Format location — collapse 4+ locations into a dropdown."""
    loc = clean_location(str(location)) if location and str(location) != "nan" else "N/A"
    if loc == "N/A":
        return "N/A"
    parts = [html.escape(p.strip()) for p in loc.split(",")]
    parts = [p for p in parts if p]
    if not parts:
        return "N/A"
    if len(parts) <= 3:
        return "<br>".join(parts)
    joined = "<br>".join(parts)
    return f"<details><summary><strong>{len(parts)} locations</strong></summary>{joined}</details>"


def visa_cell(row) -> str:
    if str(row.get("visa_role") or "").strip():
        return "role"
    if str(row.get("visa_sponsor") or "").strip() == "true":
        return "company"
    return ""


def format_company(company: str, prev_company: str, age: str, prev_age: str,
                   link: str | None = None, title: str = "") -> str:
    """Return company HTML. Wraps in anchor when a job URL is provided.

    ``title`` carries the untruncated display name, so a name clipped to the
    table column is still readable on hover.
    """
    escaped = html.escape(company)
    if company.lower() in FAANG_PLUS:
        base = f"🔥 <strong>{escaped}</strong>"
    else:
        base = f"<strong>{escaped}</strong>"

    cell = f"↳ {base}" if company == prev_company and age == prev_age else base
    attrs = f' title="{html.escape(title, quote=True)}"' if title else ""

    if link:
        safe_link = html.escape(link, quote=True)
        return f'<a href="{safe_link}"{attrs}>{cell}</a>'
    return cell


_ROLE_ACRONYMS = frozenset({
    "ai", "api", "aws", "b2b", "b2c", "cad", "cna", "cnc", "cpa",
    "cs", "dei", "dsp", "eeo", "ehs", "emt", "eu", "fpga", "gcp",
    "gis", "hr", "hvac", "it", "lp", "lpn", "mba", "ml", "osha",
    "phd", "pr", "qa", "rf", "rn", "saas", "sql", "stem", "ui",
    "uk", "us", "usa", "ux",
})
_ROLE_ROMAN = frozenset({"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"})
_ROLE_SMALL = frozenset({"a", "an", "and", "at", "by", "for", "in", "of", "on", "or", "the", "to", "with"})


def _title_role_word(word: str, first: bool = False, last: bool = False) -> str:
    if not any(character.isalpha() for character in word):
        return word
    low = word.lower()
    if low in _ROLE_ACRONYMS or low in _ROLE_ROMAN:
        return word.upper()
    if low == "co-op":
        return "Co-op"
    if low in _ROLE_SMALL and not first and not last:
        return low
    parts = re.split(r"([-/])", word)
    return "".join(
        part if part in "-/" else part[:1].upper() + part[1:].lower()
        for part in parts
    )


def clean_role(role) -> str:
    """Repair a job title's presentation without changing its meaning.

    Collapses whitespace, drops markup, entities and dangling separators, and
    recases a title only when the whole title is shouting (all caps). Mixed-case
    titles such as "iOS Developer" are left exactly as published, and no token
    is added, removed or reordered, so internship, co-op, level and location
    distinctions survive.
    """
    text = html.unescape(str(role or ""))
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("\u00a0", " ").replace("\u200b", "").replace("\ufeff", "")
    text = re.sub(r"\s*([|•·])\s*", r" \1 ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = text.strip(" -–—|•*·:;,/")
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""
    words = text.split(" ")
    # Only a wholly shouting title is repaired. A majority-caps rule rewrote
    # legitimate titles such as "URO R&D Co-op (MAY- DEC) 2027" into
    # "Uro R&d Co-op (may- Dec)" — month and acronym damage is worse than
    # leaving the published casing alone.
    shouting = any(character.isalpha() for character in text) and text == text.upper()
    if shouting:
        text = " ".join(
            _title_role_word(word, first=index == 0, last=index == len(words) - 1)
            for index, word in enumerate(words)
        )
    return text


def role_cell(role: str) -> str:
    """Table cell for a title: wraps, and exposes the full text when clipped."""
    full = str(role or "").strip()
    shown = truncate(full, MAX_ROLE_LEN)
    attrs = f' title="{html.escape(full, quote=True)}"' if shown != full else ""
    return (f'<td{attrs} style="word-break:break-word; overflow-wrap:anywhere;">'
            f"{html.escape(shown)}</td>")


def build_table(rows: list[str]) -> str:
    """Wrap rows in a full HTML table and keep it within GitHub's viewport width."""
    return (
        '<table style="width:100%; table-layout:fixed; border-collapse:collapse;">\n'
        '<colgroup>\n'
        '<col style="width:14%">\n'
        '<col style="width:42%">\n'
        '<col style="width:22%">\n'
        '<col style="width:8%">\n'
        '<col style="width:8%">\n'
        '<col style="width:6%">\n'
        '</colgroup>\n<thead>\n<tr>\n'
        '<th style="text-align:left; white-space:normal;">Company</th>\n'
        '<th style="text-align:left; white-space:normal;">Role</th>\n'
        '<th style="text-align:left; white-space:normal;">Location</th>\n'
        '<th style="text-align:center; white-space:normal;">Application</th>\n'
        '<th style="text-align:center; white-space:normal;">Age</th>\n'
        '<th style="text-align:center; white-space:normal;">H-1B</th>\n'
        "</tr>\n</thead>\n<tbody>\n"
        + "\n".join(rows)
        + "\n</tbody>\n</table>"
    )
