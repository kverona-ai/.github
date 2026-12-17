<div align="center">

<a href="https://www.kverona.us/" target="_blank">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-zh-light.svg">
    <img alt="Kverona LLC — AI 基础设施 · 开源生态 · 软件定制工程" src="./assets/hero-zh-dark.svg" width="100%">
  </picture>
</a>

<br>

[English](https://github.com/kverona-ai) · **简体中文** · [官方网站](https://www.kverona.us/) · [服务定价](https://www.kverona.us/pricing.html) · [客户面板](https://www.kverona.us/portal.html) · [品牌资产库](https://github.com/kverona-ai/.github/tree/main/brand)

<br>

<a href="https://www.kverona.us/"><img alt="官方网站" src="https://img.shields.io/badge/官方网站-kverona.us-0B1D4A?style=for-the-badge&labelColor=1E293B&logo=safari&logoColor=white"></a>
<a href="https://www.kverona.us/contact.html"><img alt="免费咨询" src="https://img.shields.io/badge/免费咨询-48小时出方案-1D4ED8?style=for-the-badge&labelColor=0B1D4A&logo=lightning&logoColor=white"></a>
<a href="mailto:support@kverona.llc"><img alt="商务联系" src="https://img.shields.io/badge/商务联系-support%40kverona.llc-0284C7?style=for-the-badge&labelColor=0F172A&logo=gmail&logoColor=white"></a>
<a href="https://github.com/kverona-ai"><img alt="开源协议" src="https://img.shields.io/badge/开源协议-Apache--2.0_%26_MIT-334155?style=for-the-badge&labelColor=0F172A&logo=opensourceinitiative&logoColor=white"></a>

<br>

<a href="https://github.com/kverona-ai"><img alt="公开开源仓库" src="https://img.shields.io/badge/公开仓库-9-0B1D4A?style=flat-square&labelColor=1E293B&logo=github&logoColor=white"></a>
<a href="https://github.com/kverona-ai/hufu/releases/latest"><img alt="Hufu 最新版本" src="https://img.shields.io/github/v/release/kverona-ai/hufu?style=flat-square&label=Hufu&labelColor=0F172A&color=1D4ED8"></a>
<a href="https://github.com/kverona-ai/workroam/releases/latest"><img alt="Workroam 最新版本" src="https://img.shields.io/github/v/release/kverona-ai/workroam?style=flat-square&label=Workroam&labelColor=0F172A&color=0284C7"></a>
<a href="https://github.com/kverona-ai/factors16-scoring-spec/releases/latest"><img alt="Factors16 规范版本" src="https://img.shields.io/github/v/release/kverona-ai/factors16-scoring-spec?style=flat-square&label=Factors16%20Spec&labelColor=0F172A&color=334155"></a>
<a href="https://github.com/kverona-ai/ibew-jatc-aptitude-dataset/releases/latest"><img alt="ElecPrep 数据集版本" src="https://img.shields.io/github/v/release/kverona-ai/ibew-jatc-aptitude-dataset?style=flat-square&label=ElecPrep%20Data&labelColor=0F172A&color=334155"></a>

</div>

---

## 01 // 核心定位与工程矩阵

**Kverona LLC**（美国怀俄明州注册）是一家聚焦 **AI Agent 基础设施**、**高可靠开源开发者工具与开放数据规范**，以及 **端到端商业软件定制** 的独立工程工作室。我们的理念很简单：**实用的软件，漂亮地完成。**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pillars-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pillars-zh-light.svg">
    <img alt="Kverona LLC 三大核心支柱：AI 系统与 Agent 基础设施、开源工具与开放数据规范、端到端软件定制" src="./assets/pillars-zh-dark.svg" width="100%">
  </picture>
</p>

---

## 02 // AI 原生研发开源工具链

现代研发团队每天都在多台设备之间协作多个 AI Coding Agent。我们正在用 Rust 与现代工程标准，打造一套完整的开源 AI 研发闭环：

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/ecosystem-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/ecosystem-zh-light.svg">
    <img alt="Kverona AI 研发工具链闭环：Hufu -> Workroam -> Sluice -> AISearchView" src="./assets/ecosystem-zh-dark.svg" width="100%">
  </picture>
</p>

### 开源 AI 与开发者基础设施

| 项目 | 技术栈与实时状态 | 核心能力 |
| :--- | :--- | :--- |
| **[Hufu](https://github.com/kverona-ai/hufu)** | ![Rust](https://img.shields.io/badge/Rust-0F172A?style=flat-square&logo=rust&logoColor=white) ![Stars](https://img.shields.io/github/stars/kverona-ai/hufu?style=flat-square&labelColor=0F172A&color=1D4ED8) ![Release](https://img.shields.io/github/v/release/kverona-ai/hufu?style=flat-square&labelColor=0F172A&color=0284C7) ![License](https://img.shields.io/badge/Apache--2.0-334155?style=flat-square) | **可插拔指挥官的多 Agent 调度层。** 任意 Agent 担任规划与评审，任意其他 Agent 执行任务（支持 Codex、Claude Code、Antigravity、Grok Build、Kimi Code 与 ACP 协议），提供 6 平台预编译二进制。 |
| **[Workroam](https://github.com/kverona-ai/workroam)** | ![Rust](https://img.shields.io/badge/Rust-0F172A?style=flat-square&logo=rust&logoColor=white) ![Stars](https://img.shields.io/github/stars/kverona-ai/workroam?style=flat-square&labelColor=0F172A&color=1D4ED8) ![Release](https://img.shields.io/github/v/release/kverona-ai/workroam?style=flat-square&labelColor=0F172A&color=0284C7) ![License](https://img.shields.io/badge/Apache--2.0-334155?style=flat-square) | **面向 AI Coding Agent 的自托管工作区跨机交接工具。** 通过自有 S3 存储桶实现端到端加密同步（代码、Git 状态、Rules、MCP/Skills 与上下文），原生支持 macOS / Windows / Linux。 |
| **[Sluice](https://github.com/kverona-ai/sluice)** | ![Rust](https://img.shields.io/badge/Rust-0F172A?style=flat-square&logo=rust&logoColor=white) ![Stars](https://img.shields.io/github/stars/kverona-ai/sluice?style=flat-square&labelColor=0F172A&color=1D4ED8) ![License](https://img.shields.io/badge/Apache--2.0-334155?style=flat-square) | **面向 AI 编程时代的 GPU 渲染 IDEA 级 Git 审查工作台。** 可视化提交泳道、每次提交自动标注 Agent 徽章、可视化逐行复选暂存，牢牢守住代码历史闸门。 |
| **[DSH Arc](https://github.com/kverona-ai/dsh-arc)** | ![TypeScript](https://img.shields.io/badge/TypeScript-0F172A?style=flat-square&logo=typescript&logoColor=white) ![Stars](https://img.shields.io/github/stars/kverona-ai/dsh-arc?style=flat-square&labelColor=0F172A&color=0284C7) | **DeepSeek Harness 中英双语交互式架构解析站。** 用积木模型对照真实源码讲透 Cordis 插件树、仅追加会话日志、能力 Seam 与事件总线。 |

<details>
<summary><strong>一行命令安装跨平台二进制（Homebrew &amp; Scoop 官方源）</strong></summary>

```bash
# macOS / Linux（Homebrew — kverona-ai/homebrew-tap）
brew install kverona-ai/tap/workroam
brew install --cask kverona-ai/tap/workroam-desktop

# Windows（Scoop — kverona-ai/scoop-bucket）
scoop bucket add kverona https://github.com/kverona-ai/scoop-bucket
scoop install kverona/workroam
```

分发仓库：[`homebrew-tap`](https://github.com/kverona-ai/homebrew-tap) · [`scoop-bucket`](https://github.com/kverona-ai/scoop-bucket)

</details>

---

### 线上 SaaS 平台与开放数据规范

| 产品 | 线上访问 | 开源仓库 | 产品简介 |
| :--- | :--- | :--- | :--- |
| **AISearchView** | [aisearchview.com](https://aisearchview.com/) | 商业 SaaS + 远程 MCP | 统一 **GEO（AI 搜索引擎推荐可见度）+ SEO + ASO** 智能分析与遥测平台，支持多模型真实联网引用存证与远程 Streamable HTTP MCP 接入。 |
| **Factors16** | [factors16.com](https://factors16.com/) | [factors16-scoring-spec](https://github.com/kverona-ai/factors16-scoring-spec) | MIT 协议 16 因素心理测量计分开源规范（IPIP-16PF、CTT SEM 与 Kelley 真分数回归），提供零依赖 TypeScript / Python 等价 SDK（`pip install factors16-scorer`）。 |
| **ElecPrep** | [elecprep.com](https://elecprep.com/) | [ibew-jatc-aptitude-dataset](https://github.com/kverona-ai/ibew-jatc-aptitude-dataset) | 面向美国电工学徒考试的纯前端模拟平台，底层开源 18 个经过一手核验的美国 IBEW/JATC 分会公开数据集与防夏令时误差 PEF 截止期计算器。 |

---

## 03 // 研发增速与生态增长数据

以下增长看板由 GitHub Actions 每日定时从 `kverona-ai` 真实组织数据自动刷新，全面呈现累计工程提交增速、月度交付系统数、版本发布与多语言生产栈构成：

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/growth-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/growth-zh-light.svg">
    <img alt="Kverona LLC 工程研发增速与开源生态增长看板" src="./assets/growth-zh-dark.svg" width="100%">
  </picture>
</p>

---

## 04 // 动态品牌识别系统 — The Golden KV Ligature

我们的品牌标志将 **`K` 与 `V` 一气呵成融为黄金连体**，以深海克莱因蓝（`#0B1D4A → #1D4ED8`）配一抹冰蓝折面（`#38BDF8`）点亮立体层次，并支持三种精密工程动态演化形态：

<p align="center">
  <a href="https://github.com/kverona-ai/.github/tree/main/brand">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/brand-morph-zh-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/brand-morph-zh-light.svg">
      <img alt="Kverona LLC — 黄金连体 KV 动态品牌识别系统" src="./assets/brand-morph-zh-dark.svg" width="100%">
    </picture>
  </a>
</p>

---

## 05 // 软件定制咨询与 AI 业务实施

无论你需要从 0 到 1 打造商业 SaaS、定制 Web / 移动应用、集成第三方 API，还是落地企业级 AI 自动化工作流，**Kverona LLC** 提供透明报价、在线电子签约（E-SIGN Act）、Stripe 安全支付与实时客户进度面板。

<p align="center">
  <a href="https://www.kverona.us/pricing.html" target="_blank">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/studio-zh-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/studio-zh-light.svg">
      <img alt="Kverona LLC 软件定制咨询与透明定价" src="./assets/studio-zh-dark.svg" width="100%">
    </picture>
  </a>
</p>

<div align="center">

<a href="https://www.kverona.us/contact.html"><img alt="预约免费咨询" src="https://img.shields.io/badge/预约免费咨询-48小时出方案-1D4ED8?style=for-the-badge&labelColor=0B1D4A&logo=calendly&logoColor=white"></a>
<a href="https://www.kverona.us/pricing.html"><img alt="查看服务定价" src="https://img.shields.io/badge/查看服务定价-%244%2C800起-0284C7?style=for-the-badge&labelColor=0F172A&logo=stripe&logoColor=white"></a>
<a href="https://www.kverona.us/portal.html"><img alt="实时客户面板" src="https://img.shields.io/badge/客户进度面板-实时里程碑追踪-334155?style=for-the-badge&labelColor=0F172A&logo=statuspage&logoColor=white"></a>

</div>

---

## 生产级全栈技术能力

<div align="center">

![Rust](https://img.shields.io/badge/Rust-0B1D4A?style=flat-square&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-0B1D4A?style=flat-square&logo=go&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-0B1D4A?style=flat-square&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-0B1D4A?style=flat-square&logo=python&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-0B1D4A?style=flat-square&logo=swift&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-0B1D4A?style=flat-square&logo=kotlin&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-0B1D4A?style=flat-square&logo=nextdotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0B1D4A?style=flat-square&logo=postgresql&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare-0B1D4A?style=flat-square&logo=cloudflare&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-0B1D4A?style=flat-square&logo=docker&logoColor=white)

</div>

---

<div align="center">

**Kverona LLC** · `30 N Gould St Ste R, Sheridan, WY 82801 · United States`

[kverona.us](https://www.kverona.us/) · [support@kverona.llc](mailto:support@kverona.llc) · [AISearchView](https://aisearchview.com/) · [Factors16](https://factors16.com/) · [ElecPrep](https://elecprep.com/)

<sub>数据集勘误联系：<code>support@elecprep.com</code> · <a href="https://elecprep.com/state-jatc-requirements">美国 50 州 JATC 目录</a> · <a href="https://elecprep.com/gan-aptitude-test">GAN &amp; PEF 指南</a></sub>

</div>
