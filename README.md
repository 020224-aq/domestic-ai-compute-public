# 国产算力动态研究看板（公开脱敏版）

**在线看板**：https://020224-aq.github.io/domestic-ai-compute-public/

数据快照：**2026-12-24（revision `2026-12-24-daily`）**，产品 51 条、周报 8 期。

> 本仓库为公开脱敏版；已去掉 2 条内部调研来源的文档链接与「内部调研」字样（改标为「研究整理」），其余数据均来自公开信息源。完整来源见内部私有仓库。

## 结构

| 层 | 文件 | 说明 |
|---|---|---|
| 前端 | `index.html` | 单文件看板（React 内联、无需构建），数据内嵌在 `window.RESEARCH_DATA` |
| 静态数据 | `api/data`、`api/weekly` | 页面用 `fetch('api/data')`、`fetch('api/weekly')` 读取的静态 JSON |
| 后端源码 | `server.cjs` | Node 原生 http、零依赖；含 `/api/health`、`/api/data`、`/api/weekly`、`POST /api/data`、`POST /api/chat`、`POST /api/research/summary` |
| 种子 | `research-data.json`、`weekly.json` | `server.cjs` 启动初始数据 |
| 工具 | `scripts/embed_snapshot.py` | 把 `api/data` 同步进 `index.html` |

## GitHub Pages

仓库推到 GitHub 的 `main` 分支根目录，Settings → Pages 选 `main` / `/` 即可（本仓库已启用）。

静态模式下 `api/data`、`api/weekly` 是仓库里的 JSON 文件，页面照常读取；`POST /api/data`（数据热更新）、`/api/chat`、`/api/research/summary` 在 Pages 上不可用。

### 更新数据

```bash
# 用新的快照覆盖 api/data（以及可选的 api/weekly）
python scripts/embed_snapshot.py     # 同步进 index.html
git add -A && git commit -m "data: 更新快照" && git push
```

## 本地运行（带后端）

```bash
node server.cjs        # http://localhost:8080
```
