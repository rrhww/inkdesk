# 认知地图

> 不记录「有什么功能」，记录「你对代码的理解深度」。诚实比完整重要——写「我不知道为什么这样写」比留空有用。

## 已理解（能给别人讲清楚）

### 统一后的运行架构（2026-08-13 仓库统一）

- 主线 = 纯文件图谱架构（origin/main 收敛结果）+ K1-K3 知识健康与任务工作流（原 codex 分支 50ca959 移植）+ K0 方向文档。PostgreSQL/CRUD/Dev Run Console 已不在运行链路。
- `main.py` 的 `create_app()` 组合五个运行时：
  - `GraphIndexRuntime`：扫描 Vault wiki + repo Markdown → `GraphSnapshot`（version/generatedAt/nodes/edges），快照落 `.inkdesk/graph/snapshot.json`；Watchdog + debounce refresh；事件经 `events.publish_runtime` 进 SSE
  - `KnowledgeService(graph_runtime)`：纯内存只读视图，叠在 snapshot 上，产出 topics/search/briefing/sources/document
  - `KnowledgeHealthRuntime(graph_runtime)`：claims/evidence/signals/reviews，**stdlib sqlite3 WAL 本地投影**（`INKDESK_DATABASE_PATH` 或 `server/.data/inkdesk.sqlite`）
  - `TaskRuntime(task_graph_snapshot, on_change)`：development_tasks 表（同样 sqlite3），创建后 `threading.Timer(0.05)` 异步装配上下文；`TaskEventBus` 桥接 asyncio loop（lifespan 首行 `attach_loop`）→ `/api/tasks/stream`
  - `EngineRuntime` + `TechSolutionRuntime` + `HarnessAuditRuntime`：内存 Kahn/BFS DAG、tech-solution skill 流、harness 审计（JSONL 事件、五维评分、权限决策、Claude 只读 executor）
- SSE 契约三条并存，事件名互不冲突：`graph.snapshot`/`graph.updated`（/api/graph/stream）、`knowledge.updated`（/api/knowledge/stream）、`tasks.updated`（/api/tasks/stream）；心跳统一 `graph_sse_heartbeat_seconds`
- `engine.py` 的 `WorkflowScheduler` 在 SSE 边界把 `stage.*/workflow.*` 改名为 `task.*/dag.*`——对外事件契约与旧版 KahnDagScheduler 一致，所以 K1-K3 移植时 engine 零改动
- `conftest.py` 必须注入 `INKDESK_DATABASE_PATH`：create_app 无条件构造两个 sqlite 运行时，不隔离会污染 `server/.data/`
- Web：`@xyflow/react` v12 全量替换 reactflow v11（仅 5 个组件/lib + 1 个测试 mock 涉及）；`server-api.ts` 统一走 `resolveApiBaseUrl()`（浏览器内 `/api` 同源，Next 代理 8080），K1-K3 的 `API_BASE` 8000 硬编码已消除
- 路由：`/app/wiki` 知识看板（主入口）→ `/app/wiki/[id]` 简报 → `/app/wiki/graph` 图谱（辅助）→ `/app/tasks` 任务收件箱 → `/app/health` 信号处置 → `/app/runs/[runId]` 只读检查器

### 毕设对齐定位决策（2026-08-13）

- 毕设课题《面向 Coding Agent 的代码仓库知识中心》= inkdesk 本体，保留 Python 栈（课题建议书技术栈段改为实际栈）
- 贡献点三层：工程载体层（AST 结构解析 + 语义检索 + 混合检索，不宣称创新）/ 主贡献（任务感知上下文组装 + 检索质量评测闭环）/ 第二贡献（知识沉淀与约束记忆）
- 路线图：K 线（K0-K5 产品阶段）不动，新增并行 CS 线（CS0 选型 → CS1 结构解析 → CS2 语义/混合检索 → CS3 评测闭环）；交汇点 CS1→K1 简报代码字段、CS2→K3 Context Pack、CS3→L1 Evaluation
- 业界结论（写入 thesis 文档）：代码 RAG 管线是 commodity（Cursor/Qoder/Windsurf 内置 + 几十个开源同构项目）；MCP 已成基础设施；真实空白是 Context Engineering / 约束记忆 / 检索评测闭环
- 权威链：`08-13 方向修订 → 08-04 路线图 → 产品四件套 → thesis 文档 → 领域模型`

### 知识看板简报提取算法（2026-08-13 实测）

- `knowledge.py` 的简报按页面结构提取：`## 当前理解` / `## 关键决策` / `## 未解问题` 标题**精确匹配**（casefold 后整串相等，如「技术决策与约束」不匹配「决策」），取标题下列表项
- 主题卡摘要 = frontmatter `summary` 字段（截断 240 字），否则取正文第一个非 `#` 行——所以正文首行放 blockquote 注记会污染摘要
- 来源（sources）只来自图谱边（正文 `[[...]]`/`(...)` 链接到 kind=source 节点），**frontmatter 的 `source_file`/`related` 字段不产生边**——概念页若无正文链接，简报显示「来源覆盖 unsupported」、可信度 25%
- vault wiki 页面是看板的实际数据源：页面结构直接决定简报质量，重写概念页时必须带 summary + 当前理解/关键决策章节

### 移植接缝的教训（674db02 坏 merge）

- 坏 merge 把 27 个文件、261 处冲突标记直接提交并推送。根源：两侧是不同架构（DB 时代 vs 纯文件图谱），不是行级冲突。
- 正确做法不是「修 merge」，而是「以一侧为底做功能移植」：全新/独有文件 `git checkout <src> -- <path>` 整体搬入，接缝文件以底版为基础手工重接（路由注册、模型追加、配置不动），每步用测试守住。
- 移植判断的关键证据：`graph_index.py` 的公共 API（`refresh/current/scanner.read_document/version=="empty"`）两侧一致，才能让 knowledge.py 零修改依赖它；`WorkflowScheduler` 的兼容改名同理。

## 模糊区

- `knowledge.py` 的 topic 提取与信号生成细节（stale/unsupported/conflicting 信号的触发条件与置信度公式——已理解简报的章节提取与来源边逻辑，信号触发条件未逐行读）
- `knowledge_health.py` / `tasks.py` 的 sqlite 表结构与并发语义（WAL + IF NOT EXISTS 已知，事务边界未细看）
- harness 的 Claude executor 实际运行路径（宿主机 safe mode + PreToolUse Policy）——只读过 README 描述，未跑过真实 executor
- e2e 全链路（`npm run e2e` 与 `e2e:fullstack`）在统一后尚未实跑（需要起本地服务）

## 黑盒区（完全不懂）

- `tech_solution.py` 与 harness 的 LLM provider 链路（deterministic 之外的模式）
- xyflow v12 的运行时差异（已做 import/泛型级迁移，但画布交互的深层行为未验证）

## 历史记录（不在主线，供追溯）

- DB 时代架构（Dev Run Console 六阶段状态机、Skill SDK 三层校验、F01-F04 迁移、Alembic 权威、模块化应用组合壳）的理解记录在 git 历史中的旧版认知地图与 `docs/architecture/`、F01-F05 文档里；相关代码保留在归档分支 `rrh/f01*`~`rrh/f05*`、`rrh/feature-dev` 等（2026-08-13 已推送归档或删除）
- 仓库统一行动（2026-08-13）：30 个 worktree 全部移除、40 个本地分支收敛为 main + 7 个归档分支、坏 merge 分支删除、根目录卫生、README/AGENTS/文档索引重写对齐 K0 方向
- 毕设对齐行动（2026-08-13）：课题修订建议（docs/thesis/）+ 08-13 方向修订（CS 并行线）+ 产品四件套/README/AGENTS 定位更新 + vault wiki 四页重写（看板简报提取结构实测）+ PG 时代遗留文档清理（11 个修订、7 个标注历史）
