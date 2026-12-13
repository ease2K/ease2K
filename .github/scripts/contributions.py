"""用 GitHub 贡献日历生成主页的七周滚动图。"""
import json
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

QUERY = """
query($start: DateTime!, $end: DateTime!) {
  user(login: "ease2K") {
    contributionsCollection(from: $start, to: $end) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def load_days(start, end):
    # 使用工作流自带的仓库令牌，只查询每日计数。
    data = subprocess.check_output([
        "gh", "api", "graphql", "-f", "query=" + QUERY,
        "-f", f"start={start}T00:00:00Z", "-f", f"end={end}T23:59:59Z",
    ])
    calendar = json.loads(data)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {day["date"]: day["contributionCount"]
            for week in calendar["weeks"] for day in week["contributionDays"]}


def render(days, end):
    # 从昨天倒推 49 天，缺少任何日期时中止，保留上一张完整图。
    start = end - timedelta(days=48)
    values = [days[(start + timedelta(days=i)).isoformat()] for i in range(49)]
    if any(type(n) is not int or n < 0 for n in values):
        raise ValueError("贡献计数异常")
    totals = [sum(values[i:i + 7]) for i in range(0, 49, 7)]
    peak = max(totals)
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="152" viewBox="0 0 960 152" font-family="Arial, sans-serif">',
        f'<title>GitHub contributions · {start} – {end} · {sum(totals):,}</title>',
        '<rect width="960" height="152" rx="14" fill="#151c46"/>',
        f'<text x="32" y="64" font-size="42" font-weight="bold" fill="white">{sum(totals):,}</text>',
        '<text x="32" y="99" font-size="20" fill="white">GitHub contributions</text>',
        f'<text x="32" y="127" font-size="16" fill="#becaff">{start:%Y.%m.%d} – {end:%Y.%m.%d}</text>',
    ]
    for i, count in enumerate(totals):
        # 全零时避免除零，非零柱至少保留一个像素。
        h = max(1, round(count * 78 / peak)) if count else 0
        x = 316 + i * 91
        color = "#85dcff" if count == peak else "#9794ff"
        svg.append(f'<rect x="{x}" y="{128-h}" width="34" height="{h}" rx="4" fill="{color}"/>')
        svg.append(f'<text x="{x+17}" y="{118-h}" text-anchor="middle" font-size="16" fill="white">{count}</text>')
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    yesterday = datetime.now(timezone.utc).date() - timedelta(days=1)
    counts = load_days(yesterday - timedelta(days=48), yesterday)
    Path("assets/weeks.svg").write_text(render(counts, yesterday), encoding="utf-8")
