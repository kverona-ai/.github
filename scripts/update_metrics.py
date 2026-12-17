#!/usr/bin/env python3
"""
Auto-generates Dark & Light, English & Simplified Chinese Growth Telemetry SVGs
for https://github.com/kverona-ai in the unified Industrial Monochrome + Leica Red system.

Zero external dependencies (Python 3.9+ stdlib only).
Used locally and by .github/workflows/update-metrics.yml on a daily schedule.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request
from collections import Counter

ORG = os.environ.get("GITHUB_ORG", "kverona-ai")
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "profile" / "assets"

FONT_EN = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_ZH = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Segoe UI', sans-serif"
FONT_MONO = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

MONTH_NAMES_EN = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def last_n_months(today: dt.date, n: int = 5):
    y, m = today.year, today.month
    out = []
    for _ in range(n):
        start = dt.date(y, m, 1)
        if m == 12:
            end = dt.date(y + 1, 1, 1) - dt.timedelta(days=1)
        else:
            end = dt.date(y, m + 1, 1) - dt.timedelta(days=1)
        ym = f"{y:04d}-{m:02d}"
        out.append((
            ym,
            f"{start.isoformat()}T00:00:00Z",
            f"{end.isoformat()}T23:59:59Z",
            f"{MONTH_NAMES_EN[m]} '{str(y)[2:]}",
            f"{y % 100}年{m}月",
        ))
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    out.reverse()
    return out


def fetch_org_graphql(token: str, months_spec):
    aliases = "\n".join(
        f'              m{i}: history(since: "{since}", until: "{until}") {{ totalCount }}'
        for i, (_, since, until, _, _) in enumerate(months_spec)
    )
    query = f"""query {{
  organization(login: "{ORG}") {{
    repositories(first: 100) {{
      nodes {{
        isPrivate
        createdAt
        stargazerCount
        forkCount
        primaryLanguage {{ name }}
        releases {{ totalCount }}
        defaultBranchRef {{
          target {{
            ... on Commit {{
              total: history {{ totalCount }}
{aliases}
            }}
          }}
        }}
      }}
    }}
  }}
}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "kverona-ai-metrics-bot",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_metrics(raw: dict, today: dt.date, months_spec):
    repos = raw["data"]["organization"]["repositories"]["nodes"]
    pub = [r for r in repos if not r.get("isPrivate")]
    priv = [r for r in repos if r.get("isPrivate")]

    def _sum_commits(rs):
        s = 0
        for r in rs:
            t = (r.get("defaultBranchRef") or {}).get("target") or {}
            s += (t.get("total") or {}).get("totalCount", 0)
        return s

    total_commits = _sum_commits(repos)
    pub_commits = _sum_commits(pub)
    priv_commits = _sum_commits(priv)
    total_releases = sum((r.get("releases") or {}).get("totalCount", 0) for r in repos)
    pub_releases = sum((r.get("releases") or {}).get("totalCount", 0) for r in pub)
    total_stars = sum(r.get("stargazerCount", 0) for r in pub)

    monthly_commits = []
    monthly_new_repos = []
    for idx, (ym, _, _, _, _) in enumerate(months_spec):
        m_key_live = f"m{idx}"
        m_key_snap = f"m{ym.split('-')[1]}"
        c_sum = 0
        for r in repos:
            t = (r.get("defaultBranchRef") or {}).get("target") or {}
            entry = t.get(m_key_live) if m_key_live in t else t.get(m_key_snap)
            c_sum += (entry or {}).get("totalCount", 0)
        new_r = sum(1 for r in repos if (r.get("createdAt") or "").startswith(ym))
        monthly_commits.append(c_sum)
        monthly_new_repos.append(new_r)

    prior_commits = max(0, total_commits - sum(monthly_commits))
    cum_commits = []
    running = prior_commits
    for c in monthly_commits:
        running += c
        cum_commits.append(running)

    first_c = max(1, cum_commits[0])
    growth_mult = round(cum_commits[-1] / first_c, 1)

    prior_repos = max(0, len(repos) - sum(monthly_new_repos))
    cum_repos = []
    rr = prior_repos
    for nr in monthly_new_repos:
        rr += nr
        cum_repos.append(rr)
    first_r = max(1, cum_repos[0])
    repo_mult = round(cum_repos[-1] / first_r, 1)

    lang_counter = Counter()
    for r in repos:
        pl = (r.get("primaryLanguage") or {}).get("name")
        if pl:
            lang_counter[pl] += 1
    unique_langs = len(lang_counter)

    # Harmonized Deep Klein Blue & Ice-Azure Monochrome Palette
    buckets = [
        ("Rust", lang_counter.get("Rust", 0), "PRIMARY", "AI Infra &amp; CLIs", "AI 基础设施 / CLI"),
        ("TypeScript / JS", lang_counter.get("TypeScript", 0) + lang_counter.get("JavaScript", 0), "AZURE", "Web, SDKs &amp; Specs", "Web / SDK / 规范"),
        ("Go", lang_counter.get("Go", 0), "DEEP", "SaaS &amp; MCP Core", "SaaS / MCP 核心"),
        ("Swift &amp; Kotlin", lang_counter.get("Swift", 0) + lang_counter.get("Kotlin", 0), "SLATE1", "Native iOS / Android", "原生移动端"),
        ("Python &amp; Web", sum(v for k, v in lang_counter.items() if k not in ("Rust", "TypeScript", "JavaScript", "Go", "Swift", "Kotlin")), "SLATE2", "ML, Astro &amp; Taps", "AI / 文档 / 分发"),
    ]
    buckets = [b for b in buckets if b[1] > 0]
    total_lang_repos = max(1, sum(b[1] for b in buckets))
    peak_idx = max(range(len(monthly_commits)), key=lambda i: monthly_commits[i])

    return {
        "synced_date": today.isoformat(),
        "total_repos": len(repos),
        "pub_repos": len(pub),
        "priv_repos": len(priv),
        "total_commits": total_commits,
        "pub_commits": pub_commits,
        "priv_commits": priv_commits,
        "total_releases": total_releases,
        "pub_releases": pub_releases,
        "total_stars": total_stars,
        "unique_langs": unique_langs,
        "growth_mult": growth_mult,
        "repo_mult": repo_mult,
        "months": months_spec,
        "monthly_commits": monthly_commits,
        "cum_commits": cum_commits,
        "monthly_new_repos": monthly_new_repos,
        "cum_repos": cum_repos,
        "peak_idx": peak_idx,
        "peak_commits": monthly_commits[peak_idx],
        "buckets": buckets,
        "total_lang_repos": total_lang_repos,
    }


def smooth_path(points):
    if not points:
        return ""
    d = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    for i in range(len(points) - 1):
        x0, y0 = points[i]
        x1, y1 = points[i + 1]
        cx = (x0 + x1) / 2.0
        d.append(f"C {cx:.1f} {y0:.1f}, {cx:.1f} {y1:.1f}, {x1:.1f} {y1:.1f}")
    return " ".join(d)


def render_growth_svg(m: dict, lang: str, mode: str) -> str:
    light = mode == "light"
    t = {
        "bg0": "#FFFFFF" if light else "#060A14",
        "bg1": "#F8FAFC" if light else "#0B1222",
        "card": "#FFFFFF" if light else "#0E1629",
        "border": "#E2E8F0" if light else "#1C2944",
        "border2": "#CBD5E1" if light else "#2B3E63",
        "text": "#0B1D4A" if light else "#F8FAFC",
        "text2": "#334155" if light else "#CBD5E1",
        "muted": "#64748B" if light else "#94A3B8",
        "pill": "#F1F5F9" if light else "#111E38",
        "grid": "#E2E8F0" if light else "#192640",
        "bar": "#EFF6FF" if light else "#132240",
        "bar_stroke": "#93C5FD" if light else "#2B4A80",
        "line0": "#0B1D4A" if light else "#60A5FA",
        "line1": "#1D4ED8" if light else "#3B82F6",
        "area0": "#2563EB" if light else "#38BDF8",
        "red": "#0284C7" if light else "#38BDF8",
        "live": "#16A34A" if light else "#22C55E",
        "silver": "#1D4ED8" if light else "#60A5FA",
        "swatch": {
            "PRIMARY": "#1D4ED8" if light else "#3B82F6",
            "AZURE": "#0EA5E9" if light else "#38BDF8",
            "DEEP": "#0B1D4A" if light else "#93C5FD",
            "SLATE1": "#475569" if light else "#64748B",
            "SLATE2": "#94A3B8" if light else "#334155",
        },
    }
    ff = FONT_ZH if lang == "zh" else FONT_EN

    if lang == "zh":
        kicker = "LIVE ENGINEERING TELEMETRY · GITHUB.COM/KVERONA-AI"
        title = "工程研发增速与开源生态增长看板"
        sync_lbl = f"每日自动同步 · {m['synced_date']}"
        kpis = [
            ("01 // 累计工程提交", f"{m['total_commits']:,}", f"↑ {m['growth_mult']}× 较首月增长", f"开源 {m['pub_commits']:,} · 商业研发 {m['priv_commits']:,}", True),
            ("02 // 活跃代码仓库", f"{m['total_repos']}", f"↑ {m['repo_mult']}× 体系扩张", f"{m['pub_repos']} 公开开源 · {m['priv_repos']} 商业系统", False),
            ("03 // 正式版本发布", f"{m['total_releases']}", f"{m['pub_releases']} 个公开发布版", "Hufu v1.4 · Workroam · Factors16", False),
            ("04 // 全栈生产语言", f"{m['unique_langs']}", "跨端原生工程能力", "Rust · TS · Go · Python · Swift +5", False),
        ]
        chart_title = "累计提交增速曲线与月度新增系统（2026.08 — 2026.12）"
        leg_line = "累计工程提交"
        leg_bar = "当月新建系统数"
        peak_lbl = f"{m['months'][m['peak_idx']][4]} 研发峰值: +{m['peak_commits']} 次提交"
        stack_title = "多语言生产技术栈分布"
        stack_sub = f"覆盖 {m['total_repos']} 个组织代码库 · 零厂商锁定"
        oss_title = "OPEN-SOURCE FOOTPRINT"
        oss_line = f"{m['pub_repos']} 开源仓库 · {m['pub_releases']} 公开发布 · Apache-2.0 / MIT"
        auto_note = "数据由 GitHub Actions 每日从 kverona-ai API 实时拉取生成"
    else:
        kicker = "LIVE ENGINEERING TELEMETRY · GITHUB.COM/KVERONA-AI"
        title = "Engineering Velocity &amp; Ecosystem Growth"
        sync_lbl = f"LIVE SYNCED · {m['synced_date']}"
        kpis = [
            ("01 // TOTAL COMMITS", f"{m['total_commits']:,}", f"↑ {m['growth_mult']}× since Aug '26", f"{m['pub_commits']:,} public · {m['priv_commits']:,} studio", True),
            ("02 // ACTIVE SYSTEMS", f"{m['total_repos']}", f"↑ {m['repo_mult']}× since Aug '26", f"{m['pub_repos']} open source · {m['priv_repos']} commercial", False),
            ("03 // TAGGED RELEASES", f"{m['total_releases']}", f"{m['pub_releases']} public releases", "Hufu v1.4 · Workroam · Factors16", False),
            ("04 // STACK LANGUAGES", f"{m['unique_langs']}", "Full-Stack Native", "Rust · TS · Go · Python · Swift +5", False),
        ]
        chart_title = "Cumulative Commit Velocity &amp; Monthly Systems Shipped"
        leg_line = "Cumulative Commits"
        leg_bar = "New Repos / Mo"
        peak_lbl = f"{m['months'][m['peak_idx']][3]} Velocity Peak: +{m['peak_commits']} commits"
        stack_title = "Production Polyglot Stack"
        stack_sub = f"Across {m['total_repos']} active org repositories"
        oss_title = "OPEN-SOURCE FOOTPRINT"
        oss_line = f"{m['pub_repos']} public repos · {m['pub_releases']} public releases · Apache-2.0 / MIT"
        auto_note = "Auto-refreshed daily via GitHub Actions from live kverona-ai API"

    kpi_svgs = []
    for i, (lbl, val, delta, sub, is_red) in enumerate(kpis):
        kx = 24 + i * 312
        bar_c = t["red"] if is_red else (t["text"] if i == 1 else t["silver"])
        pill_fg = t["red"] if is_red else t["text2"]
        pill_bd = t["red"] if is_red else t["border2"]
        pill_op = "0.55" if is_red else "1"
        kpi_svgs.append(f"""
  <g transform="translate({kx}, 76)">
    <rect width="296" height="102" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <rect x="16" y="0.5" width="264" height="2.5" rx="1.25" fill="{bar_c}"/>
    <g font-family="{ff}">
      <text x="18" y="26" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.0" fill="{t['muted']}">{lbl}</text>
      <text x="18" y="62" font-size="32" font-weight="800" fill="{t['text']}">{val}</text>
      <rect x="{126 if len(val)>=4 else 94}" y="41" width="{152 if len(val)>=4 else 184}" height="22" rx="5" fill="{t['pill']}" stroke="{pill_bd}" stroke-opacity="{pill_op}" stroke-width="1"/>
      <text x="{202 if len(val)>=4 else 186}" y="55.5" text-anchor="middle" font-size="11" font-weight="700" fill="{pill_fg}">{delta}</text>
      <text x="18" y="88" font-size="12" fill="{t['text2']}">{sub}</text>
    </g>
  </g>""")

    # Left Chart Panel
    c_max = max(m["cum_commits"] + [100])
    y_ceil = ((c_max + 299) // 300) * 300
    n_pts = len(m["cum_commits"])
    px0, px1 = 68, 718
    py_top, py_bot = 72, 204
    pts = []
    for i, val in enumerate(m["cum_commits"]):
        x = px0 + (px1 - px0) * (i / max(1, n_pts - 1))
        y = py_bot - (val / y_ceil) * (py_bot - py_top)
        pts.append((x, y))

    line_d = smooth_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {py_bot:.1f} L {pts[0][0]:.1f} {py_bot:.1f} Z"

    grid_svgs = []
    for step in range(4):
        gv = int(round(y_ceil * step / 3))
        gy = py_bot - (step / 3) * (py_bot - py_top)
        grid_svgs.append(f'<line x1="56" y1="{gy:.1f}" x2="732" y2="{gy:.1f}" stroke="{t["grid"]}" stroke-dasharray="3 4" stroke-width="1"/>')
        grid_svgs.append(f'<text x="48" y="{gy+4:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t["muted"]}">{gv:,}</text>')

    max_new_r = max(m["monthly_new_repos"] + [1])
    bars_svg = []
    dots_svg = []
    for i, ((x, y), val, nr, mspec) in enumerate(zip(pts, m["cum_commits"], m["monthly_new_repos"], m["months"])):
        bh = (nr / max_new_r) * 58
        by = py_bot - bh
        bars_svg.append(f'<rect x="{x-16:.1f}" y="{by:.1f}" width="32" height="{bh:.1f}" rx="4" fill="{t["bar"]}" stroke="{t["bar_stroke"]}" stroke-opacity="0.55" stroke-width="1"/>')
        mlabel = mspec[4] if lang == "zh" else mspec[3]
        bars_svg.append(f'<text x="{x:.1f}" y="222" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{t["muted"]}">{mlabel}</text>')
        bars_svg.append(f'<text x="{x:.1f}" y="236" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{t["silver"]}">+{nr} repos</text>')
        is_last = (i == n_pts - 1)
        if is_last:
            dots_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{t["red"]}" opacity="0.24" class="live-beacon"/>')
            dots_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.2" fill="{t["red"]}" stroke="{t["card"]}" stroke-width="2"/>')
        else:
            dots_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.0" fill="{t["card"]}" stroke="{t["text"]}" stroke-width="2.2"/>')
        lbl_y = max(58, y - 12)
        dots_svg.append(f'<text x="{x:.1f}" y="{lbl_y:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["text"]}">{val:,}</text>')

    # Right Stack Panel
    bar_x, bar_w = 20, 412
    seg_svgs = []
    cur_x = bar_x
    for idx, (bname, bcnt, sw_key, _, _) in enumerate(m["buckets"]):
        bcol = t["swatch"][sw_key]
        sw = (bcnt / m["total_lang_repos"]) * bar_w
        if idx == len(m["buckets"]) - 1:
            sw = (bar_x + bar_w) - cur_x
        seg_svgs.append(f'<rect x="{cur_x:.1f}" y="66" width="{max(4, sw - 2):.1f}" height="10" rx="2.5" fill="{bcol}"/>')
        cur_x += sw

    legend_svgs = []
    for idx, (bname, bcnt, sw_key, desc_en, desc_zh) in enumerate(m["buckets"]):
        bcol = t["swatch"][sw_key]
        ly = 104 + idx * 21
        pct = round(bcnt * 100 / m["total_lang_repos"])
        bdesc = desc_zh if lang == "zh" else desc_en
        legend_svgs.append(f"""
      <rect x="21.5" y="{ly-8.5}" width="8.5" height="8.5" rx="1.5" fill="{bcol}"/>
      <text x="39" y="{ly}" font-size="12.5" font-weight="700" fill="{t['text']}">{bname}</text>
      <text x="158" y="{ly}" font-size="11.5" fill="{t['muted']}">{bdesc}</text>
      <text x="432" y="{ly}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['text2']}">{bcnt} ({pct}%)</text>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 474" width="1280" height="474" role="img" aria-label="Kverona LLC Engineering Velocity &amp; Growth Telemetry">
  <defs>
    <linearGradient id="gr-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="100%" stop-color="{t['bg1']}"/>
    </linearGradient>
    <linearGradient id="gr-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['line0']}"/>
      <stop offset="72%" stop-color="{t['line1']}"/>
      <stop offset="100%" stop-color="{t['red']}"/>
    </linearGradient>
    <linearGradient id="gr-area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['area0']}" stop-opacity="{0.14 if light else 0.18}"/>
      <stop offset="100%" stop-color="{t['area0']}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .live-dot {{ animation: ledPulse 2.4s ease-in-out infinite; }}
      .live-beacon {{ transform-box: fill-box; transform-origin: center; animation: beacon 2.4s ease-in-out infinite; }}
      @keyframes ledPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes beacon {{ 0%, 100% {{ transform: scale(0.9); opacity: 0.38; }} 50% {{ transform: scale(1.48); opacity: 0.08; }} }}
      @media (prefers-reduced-motion: reduce) {{ .live-dot, .live-beacon {{ animation: none !important; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="1278" height="472" rx="18" fill="url(#gr-bg)" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Header -->
  <g font-family="{ff}">
    <text x="26" y="32" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.6" fill="{t['red']}">■ {kicker}</text>
    <text x="26" y="58" font-size="20" font-weight="700" fill="{t['text']}">{title}</text>
  </g>
  <g transform="translate(996, 22)">
    <rect width="260" height="30" rx="6" fill="{t['pill']}" stroke="{t['border2']}" stroke-width="1"/>
    <circle cx="18" cy="15" r="4" fill="{t['live']}" class="live-dot"/>
    <text x="140" y="19.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="0.8" fill="{t['text2']}">{sync_lbl}</text>
  </g>

  <!-- Top 4 KPI Cards -->
  {''.join(kpi_svgs)}

  <!-- Bottom-Left: Cumulative Velocity Area Chart -->
  <g transform="translate(24, 194)">
    <rect width="764" height="250" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g font-family="{ff}">
      <text x="20" y="28" font-size="14.5" font-weight="700" fill="{t['text']}">{chart_title}</text>
      <circle cx="484" cy="23" r="3.8" fill="{t['text']}"/>
      <text x="494" y="27" font-size="11.5" fill="{t['muted']}">{leg_line}</text>
      <rect x="640" y="18" width="10" height="10" rx="2" fill="{t['bar']}" stroke="{t['bar_stroke']}" stroke-width="1"/>
      <text x="656" y="27" font-size="11.5" fill="{t['muted']}">{leg_bar}</text>
    </g>
    <g transform="translate(20, 38)">
      <rect width="286" height="22" rx="5" fill="{t['pill']}" stroke="{t['red']}" stroke-opacity="0.45" stroke-width="1"/>
      <text x="143" y="14.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['red']}">■ {peak_lbl}</text>
    </g>
    {''.join(grid_svgs)}
    {''.join(bars_svg)}
    <path d="{area_d}" fill="url(#gr-area)"/>
    <path d="{line_d}" fill="none" stroke="url(#gr-line)" stroke-width="2.6" stroke-linecap="round"/>
    {''.join(dots_svg)}
  </g>

  <!-- Bottom-Right: Polyglot Production Stack -->
  <g transform="translate(804, 194)">
    <rect width="452" height="250" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g font-family="{ff}">
      <text x="20" y="30" font-size="15" font-weight="700" fill="{t['text']}">{stack_title}</text>
      <text x="20" y="50" font-size="12" fill="{t['muted']}">{stack_sub}</text>
      {''.join(seg_svgs)}
      {''.join(legend_svgs)}
      <rect x="20" y="198" width="412" height="36" rx="8" fill="{t['pill']}" stroke="{t['border2']}" stroke-width="1"/>
      <text x="32" y="213" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1" fill="{t['red']}">■ {oss_title}</text>
      <text x="32" y="227" font-size="11.5" font-weight="600" fill="{t['text2']}">{oss_line}</text>
    </g>
  </g>

  <text x="1254" y="463" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['muted']}">{auto_note}</text>
</svg>
"""


def main():
    parser = argparse.ArgumentParser(description="Update Kverona LLC growth telemetry SVGs.")
    parser.add_argument("--input", help="Optional local GraphQL JSON snapshot (skips network fetch)")
    parser.add_argument("--date", help="Override sync date YYYY-MM-DD (default: UTC today)")
    args = parser.parse_args()

    today = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(dt.timezone.utc).date()
    months_spec = last_n_months(today, 5)

    if args.input:
        raw = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))
    else:
        token = os.environ.get("ORG_METRICS_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            print("Error: set GITHUB_TOKEN or ORG_METRICS_TOKEN, or pass --input <json>", file=sys.stderr)
            sys.exit(1)
        raw = fetch_org_graphql(token, months_spec)

    metrics = compute_metrics(raw, today, months_spec)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "zh"):
        for mode in ("dark", "light"):
            out_path = ASSETS / f"growth-{lang}-{mode}.svg"
            out_path.write_text(render_growth_svg(metrics, lang, mode), encoding="utf-8")
    print(f"Updated 4 industrial growth SVGs in {ASSETS} (commits={metrics['total_commits']}, repos={metrics['total_repos']}, releases={metrics['total_releases']})")


if __name__ == "__main__":
    main()
