---
type: concept
created: 2026-07-10
updated: 2026-08-13
summary: 文件优先、SQLite 投影、派生索引与评测闭环：Vault Markdown 是长期真相，AI 不能直接写 wiki，检索质量评测闭环先于对外宣称检索能力
tags: [技术决策, 约束, 门禁, 评测闭环, 派生索引, MCP]
related: [system-architecture]
source_file: docs/architecture/技术决策.md
status: stable
---

# 技术决策与约束

> 本文为 2026-08-13 毕设对齐修订版。

## 当前理解

- Vault Markdown（`raw/` 和 `wiki/`）是长期真相，SQLite 仅存投影，可随时重建
- AI 不能直接写 wiki：所有变更走 Review-first 提案，owner 接受后才落入 `wiki/`
- 语义/向量索引是可重建派生索引，不构成第二真相源

## 关键决策

- 不引入 PostgreSQL 业务库；投影存 `server/.data/`（sqlite3 WAL）
- 向量存储选型为实现期决策（pgvector / sqlite-vec / FAISS，倾向 sqlite-vec）
- 检索质量评测闭环先于对外宣称检索能力：bare vs assembled 对照实验是上线门禁
- MCP 定位为基础设施兼容层（P1 可选交付），不构成产品卖点

## 仓库与前端

- 单仓库（`web/` + `server/` + `infra/`），当前是单人私有部署模型
- 前端用 Next.js App Router，同源 API 代理（rewrites `/api/**` -> 后端）
- 路由固定工作区在 `/app`，`/` 直接重定向到 `/app`，无公开阅读面

## 写入策略（关键门禁）

AI 不能直接写 wiki：所有编译和 writeback 结果先成为 Review-first 提案，只有 owner 接受后才落入 `wiki/`。明确拆开「AI 提议」与「正式知识」。

## 知识搜索策略

默认 `wiki first, raw second`；外部网页证据不自动进 vault，必须通过 Review-first 流程。

## 自研 DAG 引擎与 Claude 只读 Executor

- DAG 引擎为纯内存 Kahn/BFS 调度，SSE 流式结果，不依赖任务表或数据库
- Claude 只读 Executor 使用 safe mode，禁用 CLAUDE.md / Skills / Hooks / Plugins / MCP / Commands
- PreToolUse Policy 独立于用户权限设置执行，防止 allow 规则绕过 Harness

## 当前明确不做

- 公开文章系统
- plans / search / settings 主路径
- 多租户/多人协作
- 代码生成与自动修复（Codex 执行器当前明确返回 `EXECUTOR_NOT_AVAILABLE`）
