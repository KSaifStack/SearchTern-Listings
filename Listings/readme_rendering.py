import contextlib
import glob
import os
from datetime import UTC, datetime

import atomic_fs
import company_names
import feed_manifest
from readme_utils import (
    APPLY_BUTTON,
    BASE_URL,
    COUNTRY_NAMES,
    MAX_COMPANY_LEN,
    NORMALIZED_BLOCKED_COMPANIES,
    build_table,
    clean_company_name,
    clean_link,
    clean_role,
    days_display,
    format_company,
    format_location,
    is_english,
    normalize_company,
    role_cell,
    truncate,
    visa_cell,
)


def build_country_index(dataframe, total_rows: int) -> str:
    if "country_iso" not in dataframe.columns:
        return ""

    counts = dataframe["country_iso"].fillna("Unknown").value_counts().reset_index()
    counts.columns = ["country_iso", "count"]
    counts = counts.sort_values("count", ascending=False)

    rows = []
    for _, row in counts.iterrows():
        code = str(row["country_iso"]).strip().upper()
        count = int(row["count"])
        if code not in COUNTRY_NAMES or count < 10:
            continue

        name = COUNTRY_NAMES[code]
        pct = round((count / total_rows) * 100, 1)
        link = f"https://github.com/KSaifStack/searchtern-listings/blob/main/countries/{code}.md"
        rows.append(f"| [{name}]({link}) | {count:,} | {pct}% |")

    table = "| Country | Listings | Share |\n|---------|----------|-------|\n" + "\n".join(rows)
    return f"""### 🌍 Browse by Country

{table}

"""


def render_country_pages(dataframe, output_dir=".", generation=None):
    """Render every country page without touching disk.

    Returns ``(pending, stale, written)`` so the publication can stage the pages
    with the feed in one transaction and remove pages that no longer exist. Each
    page carries the generation marker, which makes a mixed surface detectable.
    """
    if "country_iso" not in dataframe.columns:
        return [], [], []

    countries_dir = os.path.join(output_dir, "countries")
    marker = feed_manifest.marker(generation)
    pending = []
    written = []

    for code, group in dataframe.groupby("country_iso"):
        code = str(code).strip().upper()
        if code not in COUNTRY_NAMES:
            continue

        name = COUNTRY_NAMES[code]
        count = len(group)
        today = datetime.now(UTC).strftime("%B %d, %Y")

        rows_html = []
        prev_company = None
        prev_age = None

        for _, row in group.iterrows():
            company_name = str(row["company"]).strip()
            cleaned_company = clean_company_name(company_name)
            if not cleaned_company:
                continue

            if normalize_company(cleaned_company) in NORMALIZED_BLOCKED_COMPANIES:
                continue

            employer = company_names.normalize(cleaned_company)
            company = truncate(employer.display, MAX_COMPANY_LEN)
            full_company = employer.display if company != employer.display else ""
            role = clean_role(str(row["role"]).strip())
            location = str(row["location"]).strip()
            date = str(row["date"]).strip()
            link = clean_link(str(row["link"]).strip())

            if not link:
                continue
            if not is_english(role) or not is_english(company):
                continue

            age = days_display(date)
            company_cell = format_company(company, prev_company, age, prev_age, link,
                                          title=full_company)
            prev_company = company
            prev_age = age

            rows_html.append(
                "<tr>\n"
                f'<td style="word-break:break-word; overflow-wrap:anywhere;">{company_cell}</td>\n'
                f'{role_cell(role)}\n'
                f'<td style="word-break:break-word; overflow-wrap:anywhere;">{format_location(location)}</td>\n'
                f'<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="{__import__("html").escape(link, quote=True)}" style="display:inline-block; max-width:100%;"><img src="{APPLY_BUTTON}" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>\n'
                f'<td style="white-space:nowrap;">{age}</td>\n'
                f'<td style="text-align:center; white-space:nowrap;">{visa_cell(row)}</td>\n'
                "</tr>"
            )

        if not rows_html:
            continue

        content = (
            f"# {name} — SearchTern Listings\n\n"
            f"**{count:,} listings** as of {today}\n\n"
            f"[← Back to all listings]({BASE_URL}README.md)\n\n"
            + build_table(rows_html)
            + "\n" + marker + "\n"
        )

        filepath = os.path.join(countries_dir, f"{code}.md")
        pending.append((filepath, content))
        written.append(os.path.abspath(filepath))

    stale = [path for path in glob.glob(os.path.join(countries_dir, "*.md"))
             if os.path.abspath(path) not in set(written)]
    return pending, stale, written


def generate_country_pages(dataframe, output_dir=".", generation=None):
    """Write a dedicated README page for each country, atomically.

    Stale pages are removed only after every new page is live, so a failure can
    never leave a country directory with half a generation.
    """
    pending, stale, written = render_country_pages(dataframe, output_dir, generation)
    atomic_fs.write_pairs(pending)
    for path in stale:
        with contextlib.suppress(OSError):
            os.remove(path)
    for path in written:
        print(f"Wrote countries/{os.path.basename(path)}")
    return written

def build_nav(current_page: int, total_pages: int) -> str:
    """Build previous/next nav links."""
    links = []
    if current_page > 1:
        prev_url = (
            BASE_URL + "README.md"
            if current_page == 2
            else BASE_URL + f"pages/README-{current_page - 1}.md"
        )
        links.append(f"[← Previous page]({prev_url})")
    if current_page < total_pages:
        next_url = BASE_URL + f"pages/README-{current_page + 1}.md"
        links.append(f"[Next page →]({next_url})")
    return " | ".join(links)


def _full_feed_url(digest=None):
    if feed_manifest.delivery_mode() == "release":
        # With the generation's digest the link names immutable bytes; without
        # one it falls back to the legacy stable name (an older, frozen asset).
        return feed_manifest.asset_url("searchtern.json", digest)
    return "https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/searchtern.json"


def build_header(current_page: int, total_pages: int, total_rows: int, dataframe=None,
                 feed_digest=None) -> str:
    today = datetime.now(UTC).strftime("%B %d, %Y")
    nav = build_nav(current_page, total_pages)

    if current_page == 1:
        country_section = build_country_index(dataframe, total_rows) if dataframe is not None else ""
        return f"""<div align="center">

<img src="https://raw.githubusercontent.com/KSaifStack/SearchTern/main/frontend/src/assets/Logo.png" alt="SearchTern Logo" width="200"/>

# SearchTern

### The all-in-one internship platform for college students

[![Website](https://img.shields.io/badge/Visit-SearchTern.com-1D9E75?style=for-the-badge)](https://searchtern.net/)
[![Listings](https://img.shields.io/badge/Internships-{total_rows:,}-blue?style=for-the-badge)](https://github.com/KSaifStack/SearchTern-Listings)
[![Updated](https://img.shields.io/badge/Updated-{today.replace(' ', '%20')}-orange?style=for-the-badge)](https://github.com/KSaifStack/SearchTern-Listings)

</div>

---

> 🎓 **{total_rows:,} internships & new grad roles** refreshed on a schedule from public ATS job boards and community sources.
> Finding an internship has never been harder — students are sending 500–1000+ applications just to land one.
> SearchTern breaks that cycle. [**Start your search →**](https://searchtern.net/)

---

{country_section}

---

### 🛠️ How it works

SearchTern merges three feeds into one deduplicated list:

1. **ATS scrapers** — [**jobhive**](https://github.com/stapply-ai/ats-scrapers) by [Stapply](https://data.stapply.ai)
   pulls roles straight from 45 ATS platforms (Greenhouse, Lever, Ashby, Workday & 41 more) where
   companies actually post. No LinkedIn reposts. No duplicates.
2. **Board probes** — our own scraper hits big-tech boards jobhive misses (Workday CXS sites,
   SmartRecruiters, and a handful of direct Greenhouse/Lever/Ashby boards).
3. **Community feeds** — Simplify / speedyapply / zapply internship lists, the lilguy live feed,
   SkillExchange, EchoJobs, plus Indeed, ZipRecruiter & Google results via JobSpy.

Every row is filtered to internships & new-grad roles, deduplicated, and pruned to the last 60 days.
The light tier refreshes hourly; the full run every 4 hours.

The **H-1B** column comes from federal filing data: `role` means the company filed H-1B
labor-condition applications for this job title, `company` means it sponsors H-1B but not for
this exact title, and blank means no signal. Full employer and job-title data lives in
[pages/h1b.json](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/h1b.json).

**Machine-readable feeds:** [full feed]({_full_feed_url(feed_digest)}) ·
[15-minute fast lane](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/priority.json) ·
[H-1B sponsorship data](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/h1b.json) ·
[RSS (newest 200)](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/feed.xml).
Agents can query the same data through the bundled MCP server (`Listings/searchtern_mcp.py`:
`search_jobs`, `get_job`, `recent_jobs`, `company_jobs`, `company_profile`, `stats` — free-text
search over descriptions, structured filters, and paginated results).

> jobhive does the heavy lifting — if you find it useful, ⭐ [stapply-ai/ats-scrapers](https://github.com/stapply-ai/ats-scrapers)

---

**Page {current_page} of {total_pages}**

{nav}

"""

    return (
        f"#  SearchTern Internship Listings — Page {current_page}\n\n"
        f"**Page {current_page} of {total_pages} — {total_rows:,} total listings** | "
        f"[← Back to main listing](https://github.com/KSaifStack/SearchTern-Listings/blob/main/README.md)\n\n"
        f"{nav}\n\n"
    )
