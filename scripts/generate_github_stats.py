#!/usr/bin/env python3
"""Generate real-data GitHub statistics, top languages, and contribution graph SVGs.

Uses only the Python standard library so it runs cleanly in GitHub Actions without
extra package installations. Avoids volatile timestamps in generated SVGs so
scheduled workflow runs only commit when underlying GitHub metrics change.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "kamalpraneeth")
ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

LANG_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "Java": "#B07219",
    "CSS": "#563D7C",
    "HTML": "#E34C26",
    "C": "#555555",
    "C++": "#F34B7D",
    "SCSS": "#C6538C",
    "Shell": "#89E051",
    "HCL": "#844FBA",
    "Dockerfile": "#384D54",
    "DAX": "#F2C811",
    "Power Query": "#0F766E",
    "Makefile": "#427819",
    "PowerShell": "#012456",
    "Other": "#64748B",
}


def http_get(url: str, accept: str = "application/vnd.github+json") -> str:
    headers = {
        "User-Agent": "kamalpraneeth-profile-stats/1.0",
        "Accept": accept,
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_github_profile_and_repos(username: str) -> tuple[dict, list[dict], dict[str, int]]:
    user = json.loads(http_get(f"https://api.github.com/users/{username}"))
    repos: list[dict] = []
    page = 1
    while True:
        batch = json.loads(
            http_get(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner&page={page}")
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    owned_repos = [r for r in repos if not r.get("fork")]
    lang_bytes: dict[str, int] = {}
    for repo in owned_repos:
        langs = json.loads(http_get(repo["languages_url"]))
        for lang, count in langs.items():
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)

    return user, owned_repos, lang_bytes


def fetch_contributions_calendar(username: str) -> tuple[int, list[tuple[dt.date, int, int]]]:
    page_html = http_get(
        f"https://github.com/users/{username}/contributions",
        accept="text/html,application/xhtml+xml",
    )

    cells: dict[str, tuple[dt.date, int]] = {}
    for match in re.finditer(r"<td\b([^>]+)>", page_html):
        attrs = match.group(1)
        d_m = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', attrs)
        id_m = re.search(r'id="([^"]+)"', attrs)
        lv_m = re.search(r'data-level="(\d)"', attrs)
        if d_m and id_m and lv_m:
            cells[id_m.group(1)] = (dt.date.fromisoformat(d_m.group(1)), int(lv_m.group(1)))

    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>(.*?)</tool-tip>', page_html, re.S))
    daily: list[tuple[dt.date, int, int]] = []
    for cid, (day_date, level) in cells.items():
        tip_text = tips.get(cid, "")
        cnt_m = re.search(r"(\d[\d,]*)\s+contribution", tip_text)
        count = int(cnt_m.group(1).replace(",", "")) if cnt_m else 0
        daily.append((day_date, count, level))

    daily.sort(key=lambda item: item[0])
    if not daily:
        raise RuntimeError("Could not parse contribution calendar cells from GitHub.")

    total_m = re.search(r"(\d[\d,]*)\s+contributions?\s+in\s+the\s+last\s+year", page_html)
    total = int(total_m.group(1).replace(",", "")) if total_m else sum(x[1] for x in daily)
    return total, daily


def compute_streaks(daily: list[tuple[dt.date, int, int]]) -> tuple[int, int, int, tuple[dt.date, int]]:
    active_days = sum(1 for _, c, _ in daily if c > 0)
    longest = 0
    running = 0
    for _, c, _ in daily:
        if c > 0:
            running += 1
            if running > longest:
                longest = running
        else:
            running = 0

    current = 0
    if daily:
        idx = len(daily) - 1
        # If the latest day (today UTC) has 0 so far, allow streak through yesterday
        if daily[idx][1] == 0 and idx > 0 and daily[idx - 1][1] > 0:
            idx -= 1
        while idx >= 0 and daily[idx][1] > 0:
            current += 1
            idx -= 1

    peak_day = max(daily, key=lambda item: (item[1], item[0]))
    return active_days, current, longest, (peak_day[0], peak_day[1])


def render_stats_svg(
    username: str,
    user: dict,
    owned_repos: list[dict],
    lang_bytes: dict[str, int],
    total_contribs: int,
    daily: list[tuple[dt.date, int, int]],
) -> str:
    active_days, current_streak, longest_streak, (peak_date, peak_count) = compute_streaks(daily)
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in owned_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in owned_repos)
    created_year = (user.get("created_at") or "2023")[:4]
    repo_count = len(owned_repos)
    lang_count = len(lang_bytes)

    peak_label = f"{peak_count} on {peak_date.strftime('%b %d')}" if peak_count > 0 else "0"
    streak_label = f"{current_streak}d current / {longest_streak}d max"

    # Keep metrics strictly factual and clean
    rows = [
        ("Contributions (Last 12 Months)", f"{total_contribs:,}"),
        ("Public Repositories (Owned)", f"{repo_count}"),
        ("Active Contribution Days (12M)", f"{active_days}"),
        ("Peak Daily Contributions", peak_label),
        ("Languages Across Repositories", f"{lang_count}"),
    ]

    footer_note = f"@{html.escape(username)} · Since {html.escape(created_year)} · {streak_label}"
    if total_stars > 0 or total_forks > 0:
        footer_note = f"@{html.escape(username)} · {total_stars} Stars · {total_forks} Forks · Since {html.escape(created_year)}"

    row_svg = []
    y = 60
    for idx, (label, val) in enumerate(rows):
        if idx > 0:
            row_svg.append(
                f'<line x1="24" y1="{y - 15}" x2="471" y2="{y - 15}" stroke="#1E3A5F" stroke-opacity="0.45" stroke-width="1"/>'
            )
        row_svg.append(
            f'<text x="26" y="{y}" fill="#CBD5E1" font-family="\'Segoe UI\', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="12.5" font-weight="500">{html.escape(label)}</text>'
        )
        row_svg.append(
            f'<text x="469" y="{y}" text-anchor="end" fill="#F8FAFC" font-family="\'Cascadia Code\', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" font-weight="700">{html.escape(val)}</text>'
        )
        y += 23

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-label="GitHub Overview Statistics for {html.escape(username)}">
  <defs>
    <linearGradient id="statsBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060D1A"/>
      <stop offset="100%" stop-color="#0E1E36"/>
    </linearGradient>
    <linearGradient id="statsTopBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="493" height="193" rx="12" fill="url(#statsBg)" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="24" y="1" width="120" height="2.5" rx="1.25" fill="url(#statsTopBar)"/>
  <text x="26" y="30" fill="#F8FAFC" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="15" font-weight="700">GitHub Engineering Overview</text>
  <text x="469" y="30" text-anchor="end" fill="#38BDF8" font-family="'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="600">LIVE DATA</text>
  {''.join(row_svg)}
  <text x="26" y="179" fill="#94A3B8" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="11">{footer_note}</text>
</svg>
"""


def render_top_languages_svg(username: str, owned_repos: list[dict], lang_bytes: dict[str, int]) -> str:
    total = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda item: -item[1])

    top_items = sorted_langs[:5]
    other_bytes = sum(v for _, v in sorted_langs[5:])
    if other_bytes > 0:
        top_items.append(("Other", other_bytes))

    # Build stacked bar segments (x from 26 to 469 => width 443)
    bar_x = 26.0
    bar_w = 443.0
    segments = []
    cur_x = bar_x
    for i, (lang, val) in enumerate(top_items):
        w = (val / total) * bar_w
        if i == len(top_items) - 1:
            w = (bar_x + bar_w) - cur_x
        color = LANG_COLORS.get(lang, LANG_COLORS["Other"])
        segments.append(
            f'<rect x="{cur_x:.2f}" y="50" width="{max(w, 1.0):.2f}" height="10" fill="{color}"/>'
        )
        cur_x += w

    # 2-column legend (3 rows x 2 cols = 6 items)
    legend_svg = []
    for idx, (lang, val) in enumerate(top_items[:6]):
        col = idx % 2
        row = idx // 2
        lx = 26 + col * 226
        ly = 88 + row * 27
        pct = (val / total) * 100
        color = LANG_COLORS.get(lang, LANG_COLORS["Other"])
        legend_svg.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="#E2E8F0" font-family="\'Segoe UI\', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="12.5" font-weight="600">{html.escape(lang)}</text>'
            f'<text x="{lx + 210}" y="{ly}" text-anchor="end" fill="#94A3B8" font-family="\'Cascadia Code\', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-label="Most Used Languages for {html.escape(username)}">
  <defs>
    <linearGradient id="langBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060D1A"/>
      <stop offset="100%" stop-color="#0E1E36"/>
    </linearGradient>
    <linearGradient id="langTopBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
    <clipPath id="barClip">
      <rect x="26" y="50" width="443" height="10" rx="5"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="493" height="193" rx="12" fill="url(#langBg)" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="24" y="1" width="120" height="2.5" rx="1.25" fill="url(#langTopBar)"/>
  <text x="26" y="30" fill="#F8FAFC" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="15" font-weight="700">Most Used Languages</text>
  <text x="469" y="30" text-anchor="end" fill="#94A3B8" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="11.5">{len(owned_repos)} repositories</text>
  <g clip-path="url(#barClip)">
    {''.join(segments)}
  </g>
  {''.join(legend_svg)}
  <text x="26" y="179" fill="#94A3B8" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="11">Measured by repository byte distribution via GitHub API</text>
</svg>
"""


def render_contribution_graph_svg(
    username: str, total_contribs: int, daily: list[tuple[dt.date, int, int]]
) -> str:
    # Group daily counts into ISO/Sunday-aligned weeks (up to 53 weeks)
    weeks: list[tuple[dt.date, int]] = []
    cur_week_start: dt.date | None = None
    cur_sum = 0
    for day_date, count, _ in daily:
        # Sunday-start week key
        days_since_sunday = (day_date.weekday() + 1) % 7
        week_start = day_date - dt.timedelta(days=days_since_sunday)
        if cur_week_start is None:
            cur_week_start = week_start
        if week_start != cur_week_start:
            weeks.append((cur_week_start, cur_sum))
            cur_week_start = week_start
            cur_sum = 0
        cur_sum += count
    if cur_week_start is not None:
        weeks.append((cur_week_start, cur_sum))

    active_days = sum(1 for _, c, _ in daily if c > 0)
    max_week = max((w[1] for w in weeks), default=1)
    y_max = max(10, ((max_week + 9) // 10) * 10)

    chart_x = 58.0
    chart_y = 64.0
    chart_w = 906.0
    chart_h = 138.0

    n = len(weeks)
    pts: list[tuple[float, float, dt.date, int]] = []
    for i, (w_date, w_sum) in enumerate(weeks):
        x = chart_x + (i / max(1, n - 1)) * chart_w
        y = chart_y + chart_h - (w_sum / y_max) * chart_h
        pts.append((x, y, w_date, w_sum))

    # Build polyline & area path
    line_coords = " ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)
    area_d = (
        f"M {pts[0][0]:.1f},{chart_y + chart_h:.1f} "
        + " ".join(f"L {x:.1f},{y:.1f}" for x, y, _, _ in pts)
        + f" L {pts[-1][0]:.1f},{chart_y + chart_h:.1f} Z"
    )

    # Grid lines & Y-axis labels (0, half, max)
    grid_svg = []
    for frac in (0.0, 0.5, 1.0):
        gy = chart_y + chart_h - frac * chart_h
        val = int(round(frac * y_max))
        grid_svg.append(
            f'<line x1="{chart_x}" y1="{gy:.1f}" x2="{chart_x + chart_w}" y2="{gy:.1f}" '
            f'stroke="#1E3A5F" stroke-opacity="0.55" stroke-width="1" stroke-dasharray="3 4"/>'
        )
        grid_svg.append(
            f'<text x="{chart_x - 10}" y="{gy + 4:.1f}" text-anchor="end" fill="#94A3B8" '
            f'font-family="\'Cascadia Code\', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">{val}</text>'
        )

    # Month labels along bottom
    month_svg = []
    seen_months: set[tuple[int, int]] = set()
    for x, _, w_date, _ in pts:
        ym = (w_date.year, w_date.month)
        if ym not in seen_months and x >= chart_x + 12 and x <= chart_x + chart_w - 20:
            seen_months.add(ym)
            month_svg.append(
                f'<text x="{x:.1f}" y="{chart_y + chart_h + 22:.1f}" text-anchor="middle" fill="#94A3B8" '
                f'font-family="\'Segoe UI\', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="11">{w_date.strftime("%b")}</text>'
            )

    # Data point dots for non-zero weeks
    dots_svg = []
    for x, y, _, w_sum in pts:
        if w_sum > 0:
            r = 4.2 if w_sum >= max_week * 0.6 else 3.2
            dots_svg.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#060D1A" stroke="#38BDF8" stroke-width="2"/>'
            )

    start_lbl = daily[0][0].strftime("%b %Y")
    end_lbl = daily[-1][0].strftime("%b %Y")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="245" viewBox="0 0 1000 245" role="img" aria-label="Weekly Contribution Activity Graph for {html.escape(username)}">
  <defs>
    <linearGradient id="graphBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060D1A"/>
      <stop offset="100%" stop-color="#0E1E36"/>
    </linearGradient>
    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#2563EB" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="998" height="243" rx="12" fill="url(#graphBg)" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="26" y="1" width="160" height="2.5" rx="1.25" fill="url(#lineGrad)"/>
  <text x="28" y="34" fill="#F8FAFC" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="15.5" font-weight="700">Contribution Activity Graph (Weekly Totals)</text>
  <text x="968" y="34" text-anchor="end" fill="#94A3B8" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Arial, sans-serif" font-size="12">{total_contribs:,} contributions · {active_days} active days · {html.escape(start_lbl)} – {html.escape(end_lbl)}</text>
  {''.join(grid_svg)}
  <path d="{area_d}" fill="url(#areaGrad)"/>
  <polyline fill="none" stroke="url(#lineGrad)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" points="{line_coords}"/>
  {''.join(dots_svg)}
  {''.join(month_svg)}
</svg>
"""


def write_if_changed(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    try:
        user, owned_repos, lang_bytes = fetch_github_profile_and_repos(USERNAME)
        total_contribs, daily = fetch_contributions_calendar(USERNAME)
    except (urllib.error.URLError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"Error fetching live GitHub data: {exc}", file=sys.stderr)
        return 1

    outputs = {
        ASSETS_DIR / "github-stats.svg": render_stats_svg(
            USERNAME, user, owned_repos, lang_bytes, total_contribs, daily
        ),
        ASSETS_DIR / "top-languages.svg": render_top_languages_svg(
            USERNAME, owned_repos, lang_bytes
        ),
        ASSETS_DIR / "contribution-graph.svg": render_contribution_graph_svg(
            USERNAME, total_contribs, daily
        ),
    }

    changed = []
    for path, content in outputs.items():
        if write_if_changed(path, content):
            changed.append(path.name)

    if changed:
        print(f"Updated SVGs: {', '.join(changed)}")
    else:
        print("No SVG changes detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
