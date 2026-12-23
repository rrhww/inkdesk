---
title: Inkdesk 系统架构
summary: Inkdesk 是面向 Coding Agent 的本地优先代码仓库知识中心，采用 FastAPI、Next.js、Markdown 图谱索引和可重建 SQLite 投影
updated: 2026-12-22
---

# Inkdesk 系统架构

## 产品路径

主题知识看板 -> 主题简报 -> 任务上下文装配 -> 知识健康复核。

## 技术边界

- Next.js 提供知识看板、知识图谱、任务收件箱和知识健康界面。
- FastAPI 提供图谱、知识、健康与任务 API。
- Vault Markdown 保存长期知识事实。
- 文件图谱索引和 SQLite 投影均为可重建派生数据。
- 图谱布局库仅负责前端节点排布。

DAG 工作流执行、技术方案 Skill 执行、Harness 审计及其 Run API 不属于当前项目。