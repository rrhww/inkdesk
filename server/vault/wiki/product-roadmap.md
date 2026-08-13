---
type: concept
created: 2026-07-10
updated: 2026-08-13
summary: K0-K5 产品阶段与 CS 并行技术线：K1 知识看板、K2 知识健康、K3 任务装配已实现，CS 线（代码结构知识层）未启动，K4/K5 规划中
tags: [产品规划, 路线图, K0-K5, CS线, 毕设]
related: [ai-rd-automation-llm-wiki, system-architecture]
source_file: docs/product/产品路线图.md
status: stable
---

# 产品路线图与阶段规划

> 本文为 2026-08-13 毕设对齐修订版。主归属：08-13 方向修订与 08-04 长期路线图。

## 当前理解

- 产品按 K0-K5 演进：知识内容先成熟、需求执行后扩展
- 毕设对齐后新增 CS 并行技术线（代码结构知识层），与 K 线互不阻塞
- 当前进度：K1 主题知识看板、K2 知识健康、K3 任务收件箱 + Context Pack 装配已实现

## 关键决策

- CS 线是论文交付线，不改变 K 线门禁顺序
- CS2 上线前 CS3 评测集定义必须冻结
- 向量存储选型为实现期决策（pgvector / sqlite-vec / FAISS，倾向 sqlite-vec）

## 未解问题

- CS0 选型尚未启动，embedding 模型与向量库未定
- K4 / K5 是否在毕设答辩前启动取决于时间盒

## 主开发顺序（K 线）

`K0 产品与模型校正 -> K1 主题知识看板 -> K2 证据与知识健康 -> K3 任务与上下文装配 -> K4 dashi 式任务看板 -> K5 Codex 宿主`

## 并行 CS 线（代码结构知识层）

`CS0 选型 -> CS1 代码结构解析 -> CS2 语义/混合检索 -> CS3 评测闭环`

## 用户主路径

`进入 /app/wiki -> 主题简报 ->（任务）上下文装配 -> Context Pack -> 执行 / Review`

## 阶段摘要

### K0 产品与知识模型校正
统一产品叙事、领域模型和入口：`/app/wiki` 为主入口，graph 为探索视图。
**门禁**：产品愿景、MVP、路线图、领域模型无 Dev Run-first 冲突。

### K1 主题知识看板
主题卡、搜索、简报、来源追溯、图谱跳转、文件变化刷新、只读 API + SSE。
**门禁**：三类真实查询能生成带来源简报。

### K2 证据与知识健康
Claim / Evidence / Source、stale / unsupported / conflicting / open question、人工复核、Review-first 写入边界。
**门禁**：AI 变更未经审阅不能进入正式知识。

### K3 多来源任务与上下文装配
四类来源建卡；自动检索生成 Context Pack 或明确 Knowledge Gap；`pending / searching / failed` 禁止进入执行。
**门禁**：每个进入执行的任务都有版本化 Context Pack 或 Knowledge Gap。

### K4 dashi 式研发任务看板
`Backlog -> Ready -> Doing -> Review -> Done`（含 Blocked），密集卡片、受控拖拽、人工门禁。
**门禁**：不同来源任务同一看板管理，卡片可解释上下文状态。

### K5 Codex 执行与宿主接入
全工作区 iframe、`codex exec --json`、Context Pack 注入、结果 Review 与知识回写提案。
**门禁**：Codex 失效时独立 Web 完整可用。

### CS0-CS3 代码结构知识层
CS0 选型调研；CS1 tree-sitter 结构解析（Java 优先）落派生索引；CS2 语义与混合检索；CS3 golden tasks 对照实验与回归报告（论文主实验章）。
**门禁**：CS2 上线前 CS3 评测集定义冻结；索引可全量重建。

## 当前进度（2026-08-13）

- K0 文档与模型校正：已完成
- K1 主题知识看板、K2 知识健康、K3 任务收件箱 + Context Pack 装配：已实现
- CS 线：未启动
- K4 / K5：规划中
