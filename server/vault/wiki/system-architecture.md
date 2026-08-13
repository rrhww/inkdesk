---
type: concept
created: 2026-07-10
updated: 2026-08-13
summary: Inkdesk 是面向 Coding Agent 的代码仓库知识中心：FastAPI + Next.js 本地优先架构，文件图谱索引 + SQLite 可重建投影 + 内存 DAG 引擎 + Harness 审计
tags: [架构, 技术栈, KnowledgeContextRuntime, ContextAssembly, 派生索引]
related: [ai-rd-automation-llm-wiki, product-roadmap, tech-decisions]
source_file: docs/architecture/系统总览.md
status: stable
---

# 系统架构与技术栈

> 本文为 2026-08-13 毕设对齐修订版。

## 当前理解

- Inkdesk 是面向 Coding Agent 的代码仓库知识中心：本地优先的 Knowledge Context Runtime
- `/app/wiki` 主题知识看板是第一产品主入口；主路径为 `主题简报 -> 任务上下文装配（Context Pack / Knowledge Gap）-> Harness 审计执行`
- Vault Markdown 是长期真相，UI 与索引都可从它重建

## 关键决策

- 数据层不引入 PostgreSQL 业务库：SQLite 仅存知识健康与任务投影，可随时重建
- 代码结构解析与语义检索（CS 线，规划中）定位为可重建派生索引，不构成第二真相源
- Agent 执行面只用 Claude 只读 Executor（safe mode + PreToolUse Policy）；Codex 明确返回 `EXECUTOR_NOT_AVAILABLE`

## 核心技术栈

- 前端：Next.js（App Router，同源 API 代理 `/api/**` -> 后端）
- 后端：FastAPI / Python
- 索引：纯文件图谱索引（扫描 Markdown 链接与 frontmatter，Watchdog 监听文件变化）
- 投影存储：标准库 sqlite3 WAL（`server/.data/inkdesk.sqlite`，仅存知识健康与任务投影，可随时重建）
- 调度：内存 Kahn/BFS DAG 引擎（SSE 流式，不依赖任务表或数据库）
- 执行：Claude 只读 Executor（safe mode + PreToolUse Policy）；Codex 明确返回 `EXECUTOR_NOT_AVAILABLE`

## 后端关键运行时

- `GraphIndexRuntime`（graph_index.py）— 扫描 Vault 与仓库 Markdown，构建文档关系快照，SSE 推送新快照
- `KnowledgeService`（knowledge.py）— 基于图谱快照的内存视图：主题、简报、来源、信号、复核
- `KnowledgeHealthRuntime`（knowledge_health.py）— Claim / Evidence / Signal 与健康信号投影
- `TaskRuntime`（tasks.py）— 多来源任务与上下文装配，TaskEventBus 经 SSE 推送
- `EngineRuntime` + `TechSolutionRuntime` + `HarnessAuditRuntime`（engine.py / tech_solution.py / harness/）— DAG 调度、技术方案 Skill、只读审计

## 前端关键路径

- `web/app/app/wiki` — 主题知识看板、主题简报与图谱画布
- `web/app/app/tasks` — 任务收件箱（建卡、上下文装配、状态流转）
- `web/app/app/health` — 知识健康与人工复核
- `web/app/app/runs/[runId]` — 只读 Harness Run 检查器
- `web/lib/server-api.ts` — API 与 SSE 客户端

## 任务上下文装配

`pending -> searching -> ready | gap | failed`；只有 `ready` 或 `gap` 可进入执行。CS2 就绪后 Context Pack 增加代码结构检索与预算裁剪 / 排序 / 冲突消解（论文主贡献，见 08-13 方向修订）。

## Harness 审计闭环

确定性采集仓库证据，三路只读 Specialist 并发分析，Lead 冻结五维评分与 Findings；持久 Run 以 JSONL 事件与报告保存，服务重启后可继续读取。
