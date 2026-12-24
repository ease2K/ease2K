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
    return render_weeks(totals, start, end)


def render_weeks(totals, start, end):
    peak = max(totals)
    # 两个窗口各含七天。上周为零时显示绝对变化，避免无意义的百分比。
    previous = totals[-2]
    delta = totals[-1] - previous
    change = f"{delta / previous:+.1%}" if previous else f"{delta:+d}"
    total = f"{sum(totals):,}"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="152" viewBox="0 0 960 152" font-family="Arial, sans-serif">',
        f'<title>GitHub contributions · {start} – {end} · {sum(totals):,}</title>',
        # 静态样式就是最终帧，图片代理禁用动画时仍能看到完整数据。
        """<style>
@media (prefers-reduced-motion: no-preference) {
  @keyframes grow { from { transform: scaleY(0) } }
  @keyframes roll { from { transform: translateY(18px); opacity: 0 } }
  .bar { transform-origin: 0 128px; animation: grow .42s ease-out backwards }
  .digit { animation: roll .32s ease-out backwards }
}
</style>""",
        '<rect width="960" height="152" rx="14" fill="#151c46"/>',
        '<g font-size="42" font-weight="bold" fill="white" aria-label="' + total + '">',
        *(f'<text class="digit" x="{32 + i * 24}" y="64" style="animation-delay:{i * 40}ms">{digit}</text>'
          for i, digit in enumerate(total)),
        '</g>',
        f'<text x="32" y="26" font-size="14" fill="#85dcff">Last 7 days · {change} vs prior 7</text>',
        '<text x="32" y="99" font-size="20" fill="white">GitHub contributions</text>',
        f'<text x="32" y="127" font-size="16" fill="#becaff">{start:%Y.%m.%d} – {end:%Y.%m.%d}</text>',
    ]
    for i, count in enumerate(totals):
        # 全零时避免除零，非零柱至少保留一个像素。
        h = max(1, round(count * 78 / peak)) if count else 0
        x = 316 + i * 91
        color = "#85dcff" if count == peak else "#9794ff"
        svg.append(f'<rect class="bar" style="animation-delay:{i * 55}ms" x="{x}" y="{128-h}" width="34" height="{h}" rx="4" fill="{color}"/>')
        svg.append(f'<text x="{x+17}" y="{118-h}" text-anchor="middle" font-size="16" fill="white">{count}</text>')
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    yesterday = datetime.now(timezone.utc).date() - timedelta(days=1)
    counts = load_days(yesterday - timedelta(days=48), yesterday)
    Path("assets/weeks.svg").write_text(render(counts, yesterday), encoding="utf-8")
