#!/usr/bin/env python3
"""Refresh public profile metrics for the homepage.

The site is static, so this script writes the latest successful values into
_data/profile_metrics.json. If a service blocks an automated request, the
previous value is kept instead of failing the build.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "_data" / "profile_metrics.json"
GITHUB_USER = "JackieWang9811"
GITHUB_EXTRA_REPOS = [
    "TheBrainLab/Awesome-Spiking-Neural-Networks",
    "TheBrainLab/npuslim",
]
SCHOLAR_ID = "jz4IkO0AAAAJ"
CSDN_USER = "jq_98"


def read_existing() -> dict:
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def write_metrics(metrics: dict) -> None:
    DATA_FILE.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")


def format_int(value: int | str) -> str:
    return f"{int(str(value).replace(',', '')):,}"


def fetch_text(url: str, headers: dict[str, str] | None = None) -> str:
    request_headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
    }
    if headers:
        request_headers.update(headers)

    request = urllib.request.Request(url, headers=request_headers)
    with urllib.request.urlopen(request, timeout=25) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def keep_previous_on_error(name: str, previous: dict, fetcher) -> str:
    try:
        value = fetcher()
        if value:
            print(f"{name}: {value}")
            return value
    except Exception as exc:  # noqa: BLE001 - this is a best-effort updater.
        print(f"{name}: keeping previous value after {exc!r}", file=sys.stderr)
    return previous.get(name, "")


def github_json(path: str):
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    return json.loads(fetch_text(f"https://api.github.com/{path}", headers))


def update_github_stars(metrics: dict) -> None:
    # Reuse the same counts for the profile total and the individual projects.
    counts = {}
    complete = True
    page = 1
    try:
        while True:
            query = urllib.parse.urlencode(
                {"per_page": 100, "type": "owner", "sort": "full_name", "page": page}
            )
            repos = github_json(f"users/{GITHUB_USER}/repos?{query}")
            for repo in repos:
                counts[repo["full_name"]] = int(repo["stargazers_count"])
            if len(repos) < 100:
                break
            page += 1
    except Exception as exc:
        complete = False
        print(f"Keeping previous GitHub total: {exc}", file=sys.stderr)

    for name in GITHUB_EXTRA_REPOS:
        if name in counts:
            continue
        try:
            counts[name] = int(github_json(f"repos/{name}")["stargazers_count"])
        except Exception as exc:
            complete = False
            print(f"Keeping previous stars for {name}: {exc}", file=sys.stderr)

    # Never replace the aggregate with a partial sum after a failed request.
    if complete and metrics["project_stars"].keys() <= counts.keys():
        metrics["github_stars"] = format_int(sum(counts.values()))
    for name in metrics["project_stars"]:
        if name in counts:
            metrics["project_stars"][name] = counts[name]


def fetch_google_scholar_citations() -> str:
    hosts = [
        "https://scholar.google.com",
        "https://scholar.google.com.hk",
        "https://scholar.google.com.ru",
    ]
    last_error: Exception | None = None
    for host in hosts:
        url = f"{host}/citations?hl=en&user={SCHOLAR_ID}"
        try:
            html = fetch_text(url)
            match = re.search(r'<td class="gsc_rsb_std">\s*([\d,]+)\s*</td>', html)
            if match:
                return format_int(match.group(1))
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
            time.sleep(2)
    if last_error:
        raise last_error
    raise RuntimeError("Google Scholar citation count was not found")


def fetch_csdn_views() -> str:
    url = f"https://blog.csdn.net/{CSDN_USER}"
    html = fetch_text(
        url,
        headers={
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Referer": "https://blog.csdn.net/",
        },
    )
    patterns = [
        r'<div class="user-profile-statistics-num"[^>]*>\s*([\d,]+)\s*</div>\s*'
        r'<div class="user-profile-statistics-name"[^>]*>\s*总访问量\s*</div>',
    ]
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            return format_int(match.group(1))
    raise RuntimeError("CSDN total views were not found")


def main() -> None:
    previous = read_existing()
    metrics = dict(previous)
    update_github_stars(metrics)
    metrics["google_scholar_citations"] = keep_previous_on_error(
        "google_scholar_citations", previous, fetch_google_scholar_citations
    )
    metrics["csdn_views"] = keep_previous_on_error("csdn_views", previous, fetch_csdn_views)
    metrics["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    write_metrics(metrics)


if __name__ == "__main__":
    main()
