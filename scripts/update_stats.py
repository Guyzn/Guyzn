#!/usr/bin/env python3
"""Generate profile/stats.svg using only API endpoints available to GITHUB_TOKEN."""

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from html import escape

OWNER = os.environ.get("GITHUB_OWNER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "Guyzn"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"


def request(path, params=None, headers=None):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-stats-generator",
        **(headers or {}),
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def search_count(query):
    data = request("/search/issues", {"q": query, "per_page": 1})
    return int(data.get("total_count", 0))


def main():
    user = request(f"/users/{OWNER}")
    display_name = user.get("name") or OWNER
    repos = request(f"/users/{OWNER}/repos", {"per_page": 100, "type": "owner"})
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    repo_count = len(repos)

    since = (datetime.now(timezone.utc) - timedelta(days=365)).strftime("%Y-%m-%d")
    try:
        commits = int(request(
            "/search/commits",
            {"q": f"author:{OWNER} committer-date:>={since}", "per_page": 1},
            {"Accept": "application/vnd.github.cloak-preview+json"},
        ).get("total_count", 0))
    except Exception as exc:  # noqa: BLE001
        print(f"warning: commit search failed: {exc}", file=sys.stderr)
        commits = 0

    prs = search_count(f"is:pr author:{OWNER}")
    issues = search_count(f"is:issue author:{OWNER}")

    rows = [
        ("Total Stars Earned:", stars,
         "M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25zm0 2.445L6.615 5.5a.75.75 0 01-.564.41l-3.097.45 2.24 2.184a.75.75 0 01.216.664l-.528 3.084 2.769-1.456a.75.75 0 01.698 0l2.77 1.456-.53-3.084a.75.75 0 01.216-.664l2.24-2.183-3.096-.45a.75.75 0 01-.564-.41L8 2.694v.001z"),
        ("Total Commits (last year):", commits,
         "M1.643 3.143L.427 1.927A.25.25 0 000 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 00.177-.427L2.715 4.215a6.5 6.5 0 11-1.18 4.458.75.75 0 10-1.493.154 8.001 8.001 0 101.6-5.684zM7.75 4a.75.75 0 01.75.75v2.992l2.028.812a.75.75 0 01-.557 1.392l-2.5-1A.75.75 0 017 8.25v-3.5A.75.75 0 017.75 4z"),
        ("Total PRs:", prs,
         "M7.177 3.073L9.573.677A.25.25 0 0110 .854v4.792a.25.25 0 01-.427.177L7.177 3.427a.25.25 0 010-.354zM3.75 2.5a.75.75 0 100 1.5.75.75 0 000-1.5zm-2.25.75a2.25 2.25 0 113 2.122v5.256a2.251 2.251 0 11-1.5 0V5.372A2.25 2.25 0 011.5 3.25zM11 2.5h-1V4h1a1 1 0 011 1v5.628a2.251 2.251 0 101.5 0V5A2.5 2.5 0 0011 2.5zm1 10.25a.75.75 0 111.5 0 .75.75 0 01-1.5 0zM3.75 12a.75.75 0 100 1.5.75.75 0 000-1.5z"),
        ("Total Issues:", issues,
         "M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm9 3a1 1 0 11-2 0 1 1 0 012 0zm-.25-6.25a.75.75 0 00-1.5 0v3.5a.75.75 0 001.5 0v-3.5z"),
        ("Public Repositories:", repo_count,
         "M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 110-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 01-1.072 1.05A2.495 2.495 0 012 11.5v-9zm10.5-1V9h-8c-.356 0-.694.074-1 .208V2.5a1 1 0 011-1h8zM5 12.25v3.25a.25.25 0 00.4.2l1.45-1.087a.25.25 0 01.3 0L8.6 15.7a.25.25 0 00.4-.2v-3.25a.25.25 0 00-.25-.25h-3.5a.25.25 0 00-.25.25z"),
    ]

    row_svg = []
    for idx, (label, value, icon) in enumerate(rows):
        delay = 250 + idx * 150
        row_svg.append(f'''
    <g class="stagger" style="animation-delay:{delay}ms" transform="translate(0, {idx * 25})">
      <svg class="icon" x="0" y="0" width="16" height="16" viewBox="0 0 16 16"><path fill-rule="evenodd" d="{icon}"/></svg>
      <text class="stat" x="25" y="12.5">{escape(label)}</text>
      <text class="stat" x="370" y="12.5" text-anchor="end">{value}</text>
    </g>''')

    desc = ", ".join(f"{label.rstrip(':')}: {value}" for label, value, _ in rows)
    svg = f'''<svg width="420" height="195" viewBox="0 0 420 195" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="titleId descId">
  <title id="titleId">{escape(display_name)}'s GitHub Stats</title>
  <desc id="descId">Total Stars Earned: {stars}, Total Commits  (last year) : {commits}, Total PRs: {prs}, Total Issues: {issues}, Public Repositories: {repo_count}</desc>
  <style>
    .header {{ font: 600 18px 'Segoe UI', Ubuntu, Sans-Serif; fill: #fe428e; }}
    .stat {{ font: 600 14px 'Segoe UI', Ubuntu, "Helvetica Neue", Sans-Serif; fill: #a9fef7; }}
    .icon {{ fill: #f8d847; }}
    .stagger {{ opacity: 0; animation: fadeInAnimation 0.5s ease-in-out forwards; }}
    @keyframes fadeInAnimation {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .stagger {{ opacity: 1; animation: none; }} }}
  </style>
  <rect data-testid="card-bg" x="0.5" y="0.5" width="419" height="194" rx="4.5" fill="#141321"/>
  <g data-testid="card-title" transform="translate(25, 35)">
    <text class="header" data-testid="header">{escape(display_name)}'s GitHub Stats</text>
  </g>
  <g data-testid="main-card-body" transform="translate(25, 55)">{''.join(row_svg)}
  </g>
</svg>
'''
    out_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "profile", "stats.svg")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"wrote {out_path}: stars={stars} commits={commits} prs={prs} issues={issues} repos={repo_count}")
    print(desc)


if __name__ == "__main__":
    main()
