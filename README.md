# Inkdesk

Inkdesk 是面向 Coding Agent 的本地优先代码仓库知识中心，也是本科毕业设计「面向 Coding Agent 的代码仓库知识中心」的实现载体。它把 Vault Markdown 作为长期知识来源，通过图谱和索引生成主题简报，并按研发任务装配可追溯的 Context Pack。

## 当前能力

- `/app/wiki`：主题知识看板、搜索和来源可追溯的主题简报。
- `/app/wiki/graph`：Vault 与仓库 Markdown 的知识图谱视图。
- `/app/tasks`：研发任务收件箱、上下文装配和状态流转。
- `/app/health`：知识健康信号与人工复核。
- FastAPI 后端：文件索引、知识服务、可重建的 SQLite 投影和任务服务。

DAG 工作流执行、技术方案 Skill 执行、Harness 审计与 Run 检查器已从当前产品和运行链路移除。知识图谱布局依赖仍保留，它只负责图形排布。

## 本地启动

后端需要 Python 3.12+：

```powershell
Set-Location server
python -m pip install -e ".[dev]"
python -m uvicorn inkdesk_server.main:app --host 127.0.0.1 --port 8080
```

前端需要 Node.js 20.9+：

```powershell
Set-Location web
npm install
npm run dev
```

打开 `http://localhost:3000/app/wiki`。前端默认代理到 `http://localhost:8080`，也可通过 `INKDESK_API_BASE_URL` 覆盖。

## Docker

```powershell
docker compose -f infra/docker-compose.local-docker.yml up -d --build
```

## 核心接口

- `GET /health`
- `GET /api/graph`、`GET /api/graph/document`、`GET /api/graph/stream`
- `/api/knowledge/*`：主题、搜索、简报、来源、知识信号、健康与复核
- `/api/tasks/*`：任务、上下文装配、状态流转和事件流

## 仓库结构

```text
web/       Next.js 知识看板、图谱、任务、健康工作台
server/    FastAPI 文件索引、知识服务与任务服务
infra/     本地容器配置
docs/      毕设方向、产品与架构文档
```