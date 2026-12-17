"""Render the two README charts from public GitHub timestamps, in UTC."""

from collections import Counter
from datetime import datetime, timedelta, timezone
from itertools import accumulate
from os import environ
from pathlib import Path
from subprocess import check_output
from sys import argv


def dates(endpoint, field):
    repo = environ["GITHUB_REPOSITORY"]
    result = check_output([
        "gh", "api", "--paginate", f"repos/{repo}/{endpoint}",
        "-H", "Accept: application/vnd.github.star+json" if field == "starred_at"
        else "Accept: application/vnd.github+json",
        "--jq", f".[].{field}",
    ], text=True)
    return Counter(datetime.fromisoformat(line.replace("Z", "+00:00")).date()
                   for line in result.splitlines())


def series(days, stars, commits):
    # GitHub supplies the date of each current star, including those before our window.
    base = sum(n for d, n in stars.items() if d < days[0])
    counts = list(accumulate((stars[d] for d in days), initial=base))[1:]
    return {"stars": counts, "commits": [commits[d] for d in days]}


def chart(kind, days, values, locale, dark):
    stars = kind == "stars"
    bg, edge, ink, muted = (
        ("#151822", "#343849", "#f2f1fb", "#b3bbd0") if dark else
        ("#fcfcff", "#dedfeb", "#171934", "#5d647e")
    )
    purple, teal = ("#b599ff", "#58d5c4") if dark else ("#7038d4", "#067e78")
    color = purple if stars else teal
    title = {"en": {"stars": "Stars", "commits": "Commits"},
             "zh": {"stars": "Star 趋势", "commits": "主分支提交"}}[locale][kind]
    period = "30 DAYS" if locale == "en" else "近 30 天"
    total = values[-1] if stars else sum(values)
    left, right, baseline, top = 28, 412, 181, 104
    x = lambda i: round(left + (right - left) * i / (len(days) - 1), 2)
    peak = max(max(values), 1)
    y = lambda v: round(baseline - v * (baseline - top) / peak, 2)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="440" height="228" '
        'viewBox="0 0 440 228" role="img">',
        f'<title>{title} · {total:,} · {days[0]} – {days[-1]} UTC</title>',
        f'<rect x=".5" y=".5" width="439" height="227" rx="17" fill="{bg}" stroke="{edge}"/>',
        '<g font-family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
        f'<g transform="translate(24 21)" stroke="{color}" stroke-width="2" '
        'fill="none" stroke-linecap="round" stroke-linejoin="round">',
        '<path d="m12 2 3.1 6.7 7.3.9-5.4 5 1.45 7.2L12 18.1l-6.45 3.7L7 14.6l-5.4-5 7.3-.9Z"/>'
        if stars else '<circle cx="12" cy="12" r="6.2"/><path d="M1 12h4.8m12.4 0H23"/>',
        '</g>',
        f'<text x="58" y="39" font-size="18" font-weight="600" fill="{ink}">{title}</text>',
        f'<text x="414" y="38" text-anchor="end" font-size="13" font-weight="600" '
        f'letter-spacing="1" fill="{muted}">{period}</text>',
        f'<text x="24" y="85" fill="{ink}" font-size="38" font-weight="650">{total:,}</text>',
    ]
    for level in (top, (top + baseline) / 2, baseline):
        parts.append(f'<path d="M{left} {level}H{right}" stroke="{edge}" stroke-dasharray="3 5"/>')
    if stars:
        path = f'M{left} {y(values[0])}' + ''.join(
            f'H{x(i)}V{y(n)}' for i, n in enumerate(values[1:], 1))
        parts.extend([
            f'<path d="{path}V{baseline}H{left}Z" fill="{color}" fill-opacity=".09"/>',
            f'<path d="{path}" stroke="{color}" stroke-width="3" fill="none" stroke-linejoin="round"/>',
            f'<circle cx="{right}" cy="{y(total)}" r="10" fill="{color}" fill-opacity=".14"/>',
            f'<circle cx="{right}" cy="{y(total)}" r="5" fill="{color}"/>',
        ])
    else:
        for i, n in enumerate(values):
            height = max(3, baseline - y(n))
            fill = color if n else edge
            parts.append(f'<rect x="{x(i)-4.5:.2f}" y="{baseline-height}" width="9" '
                         f'height="{height}" rx="2" fill="{fill}"/>')
    for i, align in ((0, "start"), (14, "middle"), (len(days)-1, "end")):
        label = days[i].strftime("%b %d" if locale == "en" else "%m/%d")
        parts.append(f'<text x="{x(i)}" y="211" text-anchor="{align}" '
                     f'fill="{muted}" font-size="14">{label}</text>')
    return "\n".join(parts + ["</g></svg>", ""])


def render(output):
    today = datetime.now(timezone.utc).date()
    days = [today - timedelta(days=i) for i in reversed(range(30))]
    stars = dates("stargazers?per_page=100", "starred_at")
    commits = dates(f"commits?sha=main&per_page=100&since={days[0]}T00:00:00Z", "commit.committer.date")
    output.mkdir(parents=True, exist_ok=True)
    for kind, data in series(days, stars, commits).items():
        for locale in ("en", "zh"):
            for theme in ("light", "dark"):
                path = output / f"{kind}-{locale}-{theme}.svg"
                path.write_text(chart(kind, days, data, locale, theme == "dark"), encoding="utf-8")


if __name__ == "__main__":
    render(Path(argv[1]))
