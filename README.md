# `kverona-ai/.github` — Organization Profile & Brand Kit

This repository powers the GitHub Organization homepage at [https://github.com/kverona-ai](https://github.com/kverona-ai) and hosts the **Kverona LLC — The Golden KV Ligature** brand identity system and automated growth telemetry workflow.

## Structure

- [`profile/README.md`](./profile/README.md) — Primary English organization homepage (Light & Dark adaptive).
- [`profile/README.zh-CN.md`](./profile/README.zh-CN.md) — Full Simplified Chinese organization homepage.
- [`profile/assets/`](./profile/assets/) — 24 dual-theme (`dark` / `light`), bilingual (`en` / `zh`) Deep Royal Klein Blue & Apple Gallery White SVGs.
- [`brand/`](./brand/) — **The Golden KV Ligature** brand identity kit:
  - [`kverona-kv-kinetic.svg`](./brand/kverona-kv-kinetic.svg) / [`kverona-kv-kinetic-dark.svg`](./brand/kverona-kv-kinetic-dark.svg) — Animated 3-state dynamic KV ligature (`Unified Ligature` → `Modular Split` → `Precision Spec`).
  - [`kverona-avatar-white-1024.png`](./brand/kverona-avatar-white-1024.png) / [`kverona-avatar-white-512.png`](./brand/kverona-avatar-white-512.png) — Pure Gallery White GitHub Organization Avatar (recommended).
  - [`kverona-avatar-dark-1024.png`](./brand/kverona-avatar-dark-1024.png) / [`kverona-avatar-dark-512.png`](./brand/kverona-avatar-dark-512.png) — Deep Midnight Obsidian GitHub Organization Avatar.
  - [`kverona-favicon.svg`](./brand/kverona-favicon.svg) — 64×64 crisp vector favicon for [kverona.us](https://www.kverona.us/).
  - [`kverona-social-preview-1280x640.png`](./brand/kverona-social-preview-1280x640.png) — 1280×640 OpenGraph social preview card.
  - [`variants/`](./brand/variants/) — Individual static mechanism states (`kverona-kv-ai.svg`, `kverona-kv-oss.svg`, `kverona-kv-forge.svg`).
- [`scripts/update_metrics.py`](./scripts/update_metrics.py) + [`.github/workflows/update-metrics.yml`](./.github/workflows/update-metrics.yml) — Zero-dependency daily GitHub Actions workflow refreshing `profile/assets/growth-*.svg` from live GitHub GraphQL telemetry.
