# Hi there 👋 I'm Guyzn / 盖井

I run a steel trading business. Mold steel and special alloys, mostly export. By day I deal with documents, reconcile accounts, and negotiate prices. By night I write code, killing off the repetitive, annoying trade workflows one tool at a time.

做钢材贸易的。模具钢和特种合金，出口那种。白天跑单证、对账、跟客户磨价格。晚上写代码，把那些重复的、让人烦的贸易流程，一个工具一个工具地消灭掉。

Lately I got into Vibe Coding. Not the serious project kind — when I hit a repetitive annoyance, I just have AI hammer out a tool for me. Quotations, proforma invoices, packing lists, MTCs — documents that used to need human eyes, now go from data to finished product in one click. Also built a steel grade cross-reference database, GB/AISI/DIN/JIS/EN with chemistry and mechanical properties.

最近迷上了 Vibe Coding。不是正经写项目那种，是遇到一个重复的麻烦，就直接让 AI 帮忙锤出一个工具来。报价单、形式发票、装箱单、MTC，这些以前要人盯的文档，现在从数据到成品一键生成。还搞了个钢材牌号对照数据库，GB/AISI/DIN/JIS/EN 互查，化学成分和力学性能都带着。

On the side, I also mapped out the xundu (训读) boundary in Min dialects. PostGIS for dialect points, FastAPI for data, matplotlib for charts. The character 「肉」reads bak in Chaoshan but nek in Zhangzhou/Quanzhou — how did that boundary form? I'm curious.

顺手把闽语训读的边界也做了。PostGIS 存方言点，FastAPI 出数据，matplotlib 画图。「肉」字在潮汕读 bak，在泉漳读 nek，这条边界怎么形成的，我好奇。

I've got an AI agent fleet running — Mac, NAS, Windows, Linux nodes. Wrote a four-layer memory system for them so sales agents can remember what a customer said before, what they bought, which grades they prefer. Customer files are organized too, desensitized.

开了个 AI Agent 舰队，Mac、NAS、Windows、Linux 都有节点。给它们写了套记忆系统，四层，让销售 Agent 能记住客户之前说过什么、买过什么、偏好哪个牌号。客户档案也归置好了，脱敏的。

Most of what I build is open source.

造的东西基本都开源了。

Latest obsession: I run my whole customer archive in Obsidian — plain markdown, no plugins — and I wanted a workbench on top of it that talks to the vault in real time and still flies on a mechanical hard drive. So I built one: zero-dependency Node backend, SSE push, safe write-back with byte-level backups. That became ObsidianWork, my first project born on WorkBuddy Claw.

最近的新玩具：客户档案全部放在 Obsidian 里，纯 markdown、不装插件。我想要一个跟库实时互通的工作台，还得在机械硬盘上跑得飞快。干脆自己造了一个：零依赖 Node 后端、SSE 推送、字节级备份的安全写回。这就是 ObsidianWork，第一个在 WorkBuddy Claw 上从零长到开源的项目。

## 🔧 What I build
- **Local-first workbenches** — real-time Obsidian vault sync, fast on mechanical disks
- **AI agent fleet** — Mac / NAS / Windows / Linux nodes running trade automation
- **Document tools** — pixel-perfect steel docs (quotation / PI / CI / MTC) straight from data
- **Steel data** — grade cross-reference (GB/AISI/DIN/JIS/EN), branded catalog generator, sales-agent memory
- **Desktop tools** — theming, file organization, LLM clients
- **Swift apps** — privacy-first local tools for macOS

## 🚀 Featured Projects

| Project | Description |
|---------|-------------|
| [Pinta 简体中文汉化版](https://github.com/Guyzn/Pinta) | 专门汉化构建 for Intel Mac — 648/648 条完整中文化，开箱即用 DMG（[简介页](https://guyzn.github.io/Pinta/)） |
| [ObsidianWork](https://github.com/Guyzn/obsidianwork) | Local workbench in real-time sync with your Obsidian vault — zero dependencies, mechanical-disk friendly, safe write-back |
| [workbuddy-cua-mcp](https://github.com/Guyzn/workbuddy-cua-mcp) | MCP server for Intel Mac — screenshot, mouse/keyboard, window mgmt, Chrome CDP |
| [WorkBuddy Dream Skin](https://github.com/Guyzn/workbuddy-dream-skin) | External theming tool for WorkBuddy desktop — local CDP injection, cross-platform |
| [Zozek Reader](https://github.com/Guyzn/ZozekReader) | Privacy-first ebook reader + TTS for Intel Mac |
| [sop-outline-to-docx](https://github.com/Guyzn/sop-outline-to-docx) | Turn SOP outlines into polished Word docs with TOC, branding, tables |
| [desktop-ss-file-organizer](https://github.com/Guyzn/desktop-ss-file-organizer) | Smart desktop file organizer by customer ID with conflict resolution |
| [longcat-client](https://github.com/Guyzn/longcat-client) | OpenAI-compatible client for Meituan's LongCat LLM |
| [workbuddy-daily-checkin](https://github.com/Guyzn/workbuddy-daily-checkin) | Daily auto check-in points script for WorkBuddy |
| [linkedin-diagnosis-suite](https://github.com/Guyzn/linkedin-diagnosis-suite) | 6-dimension LinkedIn marketing health diagnosis |
| [sales-agent-memory-kit](https://github.com/Guyzn/sales-agent-memory-kit) | 4-layer memory architecture + customer doc system for sales AI agents (desensitized case study) |
| [steel-grade-database](https://github.com/Guyzn/steel-grade-database) | Steel grade cross-reference (GB/AISI/DIN/JIS/EN) with chemistry, properties & query lib |
| [product-catalog-generator](https://github.com/Guyzn/product-catalog-generator) | Branded catalog pipeline: HTML → Playwright PDF → image compress → OCR check |
| [steel-trade-docs](https://github.com/Guyzn/steel-trade-docs) | Pixel-perfect steel trade doc engine (quotation/PI/PL/MTC) with contract-no hard-gates |
| [pmtad](https://github.com/Guyzn/pmtad) | Min dialect xundu (训读) boundary research — PostGIS + FastAPI + matplotlib |

## 🛠 Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![Swift](https://img.shields.io/badge/Swift-FA7343?style=flat&logo=swift&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-89E051?style=flat&logo=gnu-bash&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)
![AI/LLM](https://img.shields.io/badge/AI-LLM-ff69b4)

## 📊 GitHub Stats

![Guyzn's GitHub stats](./profile/stats.svg)
![GitHub Streak](./profile/streak.svg)

## 📫 Connect

- 💼 LinkedIn: [linkedin.com/in/guyznhuang](https://linkedin.com/in/guyznhuang/)
- 📧 Email: GuyznHastings@gmail.com

---

> ⚡ Fun fact: My AI agent fleet has its own code names and a strict set of operational iron laws.
> 冷知识：我的 AI Agent 舰队有代号，还有一套严格的操作铁律。
