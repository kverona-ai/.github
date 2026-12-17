# `kverona-ai/.github` — Organization Profile & Brand Kit

This repository powers the GitHub Organization homepage at [https://github.com/kverona-ai](https://github.com/kverona-ai) and hosts the **Kverona LLC — The Impossible Blade** industrial brand identity system and automated growth telemetry workflow.

## Structure

- [`profile/README.md`](./profile/README.md) — Primary English organization homepage (Light & Dark adaptive).
- [`profile/README.zh-CN.md`](./profile/README.zh-CN.md) — Full Simplified Chinese organization homepage.
- [`profile/assets/`](./profile/assets/) — 24 dual-theme (`dark` / `light`), bilingual (`en` / `zh`) monochrome industrial + Leica-red SVGs.
- [`brand/`](./brand/) — **The Impossible Blade** brand identity kit:
  - [`kverona-blade-kinetic.svg`](./brand/kverona-blade-kinetic.svg) — Animated 3-state precision mark (`Locked Apex` → `Precision Shear` → `Monolith Lock`).
  - [`kverona-avatar-vector-1024.png`](./brand/kverona-avatar-vector-1024.png) / [`kverona-avatar-vector-512.png`](./brand/kverona-avatar-vector-512.png) — 1:1 precision vector GitHub Organization Avatar.
  - [`kverona-avatar-studio-1024.png`](./brand/kverona-avatar-studio-1024.png) / [`kverona-avatar-studio-512.png`](./brand/kverona-avatar-studio-512.png) — Brushed-platinum studio lighting GitHub Organization Avatar.
  - [`kverona-avatar-light.svg`](./brand/kverona-avatar-light.svg) — Inverted pure-white gallery/print vector mark.
  - [`kverona-favicon.svg`](./brand/kverona-favicon.svg) — 64×64 vector favicon for [kverona.us](https://www.kverona.us/).
  - [`kverona-social-preview-1280x640.png`](./brand/kverona-social-preview-1280x640.png) — 1280×640 industrial OpenGraph social preview card.
  - [`variants/`](./brand/variants/) — Individual static mechanism states (`kverona-blade-ai.svg`, `kverona-blade-oss.svg`, `kverona-blade-forge.svg`).
- [`scripts/update_metrics.py`](./scripts/update_metrics.py) + [`.github/workflows/update-metrics.yml`](./.github/workflows/update-metrics.yml) — Zero-dependency daily GitHub Actions workflow refreshing `profile/assets/growth-*.svg` from live GitHub GraphQL telemetry.

## Updating Live Growth Telemetry

Run locally with a GitHub token (`GITHUB_TOKEN` or `ORG_METRICS_TOKEN`):

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/update_metrics.py
```

In GitHub Actions, optionally add a read-only fine-grained PAT named `ORG_METRICS_TOKEN` in repository secrets so private studio velocity counts are included alongside public open-source metrics (without exposing private repository names).
