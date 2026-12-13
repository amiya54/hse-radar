<div align="center" id="top">

# 安环情报雷达双周报

**面向船厂安环部（HSE）的安全环保动态监控** —— 自动抓取 · AI 研判 · 双周推送 · 网页归档

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-全自动运行-2088FF?style=flat-square&logo=github-actions)](https://github.com/amiya54/hse-radar/actions)
[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-网页版报告-4285F4?style=flat-square&logo=github)](https://amiya54.github.io/hse-radar/)
[![RSS](https://img.shields.io/badge/RSS-20%2B订阅源-orange?style=flat-square&logo=rss)](#数据源)
[![AI](https://img.shields.io/badge/AI-双周研判与交叉引用-FF6B6B?style=flat-square&logo=openai)](#核心功能)

</div>

<br>

## 这是什么

一条为**船厂安环（HSE）赛道**定制的情报流水线：每期自动从 20+ 个公开源抓取与安环相关的新规、事故与合规动态——安全生产法与监管执法、应急管理与事故调查、排污许可与 VOCs/危废、职业健康与劳保、消防与危化品、特种作业与设备安全、船舶行业 HSE 与 PSC 滞留——官网直采法规原文 + 媒体 RSS + Google News 检索，经 AI 分级研判生成中文双周报，推送到企业微信并在 GitHub Pages 归档成网页。

- **双周节奏**：北京时间每周五 08:00 自动发布（隔周一期）
- **零成本运行**：全部跑在 GitHub Actions 免费额度内
- **纯公开信息**：只抓公开 RSS 与官网公告，不依赖任何内部数据
- **血统**：由已稳定运行的船舶低碳情报 / 涂装雷达（同作者）原班机制改制（2026-12-13）

## 核心功能

| 功能 | 说明 |
| --- | --- |
| 法规原文直采 | 应急管理部 / 生态环境部 / 海事局 / 船级社官网公告列表直采，补文号/生效日期/强制性 |
| 主题闸 | 三道闸（词表 → 源码主题闸门 → AI 主题闸）拦截泛新闻（网安/食安/财报等） |
| 九组主题词表 | 法规原文 / 事故调查 / 安全生产 / 环保排放 / 职业健康 / 应急警示 / 消防危化 / 特种作业 / 行业 HSE |
| AI 双周研判 | 五板块（本期要览 / 法规前沿 / 事件与执法动态 / 风险分类 / 管控启示）+ 交叉引用可点回原文 |
| 跨期台账 | 归档过刊库 + 事件阶段跟踪（法规/试点/实施），观察池自动结案 |
| 看板 | ECharts 动态看板：每期命中条数、事件阶段构成 |
| 配置台 | 在线可视化编辑词表 / config.yaml / timeline.yaml，含克隆向导 |

## 数据源

- **法规原文直采**（`scripts/fetch_hse_regulations.py`，走本地 8788 服务）：
  中国船级社 CCS（规范/指南/征求意见）、中国海事局 MSA（船舶技术法规/通知公告）；
  应急管理部 MEM、生态环境部 MEE 为**实验源**（站点 gzip / JS 渲染，需实测，失效不影响其它源）。
- **媒体 RSS**：The Maritime Executive、gCaptain（3 页）、Splash 247、Hellenic、Offshore Energy、
  Seatrade、MarineLink、Marine Insight、Insurance Marine News。
- **官方 Atom**：英国 MCA 全部发布 / 法规与征求意见（SOLAS/ISM/消防/救生/PSC 含量高）。
- **Google News 检索**：国内安全生产、生态环境、职业健康、消防危化、国际职业安全、
  船舶安全管理与 PSC、船舶事故调查、国内船厂安环（需境外网络）。
- **默认关闭的源**：Safety4Sea / Green4Sea（feed 损坏）、IMO 官网（500/JS）、龙 de 船人（403）、
  英国 HSE（需实测 feed 路径）。站点恢复后在 config.yaml 把 `enabled` 改回 true 即可。

## 运行机制

```
.github/workflows/crawler.yml（隔周门控，周五 08:00 北京时间）
   ├─ gate            偶数周运行，奇数周跳过；workflow_dispatch 手动触发绕过门控
   ├─ apply_patches   运行时注入领域定制（品牌 / 板块标题 / 同义词 / HSE 主题闸门）
   ├─ fetch_hse_reg   抓官网公告 → regfeed/hse_feed.xml → 本地 8788 RSS 服务
   ├─ crawl           跑主程序（纯 RSS + AI 研判）→ index.html
   ├─ archive         过刊归档 + 跨期台账跟踪 → archive/
   └─ deploy-pages    发布到 GitHub Pages（可选用 Cloudflare Pages）

.github/workflows/clean-crawler.yml（周二/周五 21:00 UTC）
   └─ Check In       删除运行历史重置试用期 7 天熔断计时
```

## 目录结构

```
apply_patches.py              源码补丁（幂等；品牌/板块/同义词/主题闸门）
config/
  config.yaml                 RSS 源、通知、AI、显示配置
  frequency_words.txt         九组 HSE 关键词表
  ai_analysis_prompt.txt      安环部读者画像 + 五板块研判提示词
  timeline.yaml / ai_filter/  跨期时间线、AI 过滤
scripts/
  fetch_hse_regulations.py    官网法规原文直采 → RSS
  archive_and_track.py        过刊归档 + 跨期台账
trendradar/                  上游 TrendRadar 6.11.0 源码（补丁运行时注入，不改仓库）
dashboard.html               ECharts 动态看板（读 archive/ledger.json）
docs/index.html              在线情报配置台（词表/config/timeline + 克隆向导）
.github/workflows/           crawler / clean-crawler / docker / issue-guard
```

## 部署三步（新仓库）

1. **建仓库**：把本目录推到新仓库（建议名 `hse-radar`，main 分支）；Pages 来源选 **GitHub Actions**。
2. **配 Secrets**：Settings → Secrets and variables → Actions 至少添加
   `WEWORK_WEBHOOK_URL`（企微群机器人）、`AI_API_KEY`、`AI_MODEL`、`AI_API_BASE`
   （其余通道按需）。
3. **跑首轮**：Actions 页手动触发 **Get Hot News**（workflow_dispatch 绕过隔周门控），
   约 3–11 分钟；首轮产出 `index.html` 并发布到 Pages。

## 本地复现

```bash
python -m pip install -r <(echo)  # 或直接 uv sync
uv sync --frozen --no-dev
python apply_patches.py .                                  # 注入领域补丁（幂等）
python scripts/fetch_hse_regulations.py --days 365 --out regfeed/hse_feed.xml
cd regfeed && python -m http.server 8788 & cd ..           # 暴露法规直采源
uv run python -m trendradar
```

词表 / 源 / 提示词的改动都在 `config/`，改完直接重跑即可；主题闸的同义词在
`apply_patches.py` 的 `J_SYN_TABLE` 与 `SYN` 两处，改一处要同步改另一处。

## 致谢

基于开源项目 [TrendRadar](https://github.com/sansan0/TrendRadar) 定制，遵循 GPL 协议。
