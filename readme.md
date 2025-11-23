# 财经内容爬取与报告生成 Agent 项目

项目目标：构建一个可扩展的 Agent 驱动系统，用于爬取财经网站内容、结构化抽取关键信息、存储与索引，并自动生成汇总报告，支持后续的模型或检索增强问答与分析。

## 当前进展
- 项目骨架与配置：完成 CLI（init/crawl/report）、配置加载、数据模型与日志工具。
- 存储与报告：本地存储目录（raw/parsed/reports）及 Markdown 报告生成器已就绪。
- 容器化：提供基于 `python:3.9-slim` 的 Dockerfile，默认运行 `cli.py`。
- 待完成：实际爬取逻辑、解析规则、调度与测试、向量检索与智能增强。

## 核心能力
- 友好的爬虫子系统（多源、可扩展、遵守 robots.txt 与速率限制）
- 解析层：HTML → 结构化数据（文章元信息、关键数值、图表元数据）
- 存储层：原始内容 + 元数据 + 向量索引（可选）
- 报告生成器：基于模板的日报/周报/专题报告
- Agent 协调：定义任务流、调度、异常处理与可追溯日志

## 快速开始（MVP 路线）
1. 实现单一数据源爬虫（例如：指定财经网站的新闻列表）
2. 实现解析器抽取标题、时间、正文、标签与关键数值
3. 本地存储（文件夹或 SQLite）原始 HTML 与解析后 JSON
4. 简单报告生成：按日期汇总标题与摘要，输出 Markdown 或 PDF
5. 增加定时任务（cron 或 scheduler）使其自动化运行
6. 迭代加入向量化（Embeddings）与检索层、以及一个简单的 Agent 流水线

## Todo（按优先级排列）

阶段 A — MVP（高优先级）
- [x] A1. 项目骨架与配置  
  - 创建配置文件（targets、rate limits、storage path、user-agent）
  - 验收：运行 `python cli.py --config config.yml --task init` 能输出当前 targets 列表
- [ ] A2. 简单爬取器  
  - 支持单域抓取、分页、速率限制与重试
  - 验收：抓取到至少 10 篇文章并保存原始 HTML
- [ ] A3. 解析器  
  - 使用 CSS/XPath/可配置规则抽取标题、发布时间、正文、作者、标签、数值（若存在）
  - 验收：解析后生成 JSON，字段完整率 >= 90%（对样本集）
- [ ] A4. 本地存储  
  - 保存原始和解析结果（目录或 SQLite）
  - 验收：可通过命令行根据日期或关键字列出解析记录（存储模块已实现，待补充 CLI 列表/验证）
- [x] A5. 简单报告生成  
  - 报表模板（Markdown），包含标题列表、摘录和关键数值汇总
  - 验收：生成每日 Markdown 报告文件

阶段 B — 自动化与质量（中优先级）
- [ ] B1. 调度与 Agent 启动  
  - 基于 cron 或 APScheduler 定期触发抓取与报告生成
  - 验收：支持手动与定时触发，且记录运行日志
- [ ] B2. 日志与监控  
  - 集中日志、错误报警（Basic email 或 webhook）
  - 验收：错误触发时能收到通知且日志可追溯
- [ ] B3. 测试  
  - 单元测试爬虫/解析/报告生成模块
  - 验收：主要功能有测试覆盖，CI 能通过（基础）

阶段 C — 检索与智能（低优先级）
- [ ] C1. Embeddings 与向量索引  
  - 为解析后的段落生成向量并建立 ANN 索引（如 FAISS）
  - 验收：能基于自然语言查询返回相关段落
- [ ] C2. Agent 协调器  
  - 定义任务流：抓取 → 解析 → 存储 → 向量化 → 报告 → 通知
  - 验收：支持可重试的工作流与状态回滚
- [ ] C3. 报告增强  
  - 引入自然语言摘要、趋势检测与图表生成
  - 验收：报告包含自动摘要与至少一张图表（PNG/SVG）

## 合规与注意事项
- 在抓取前检查 robots.txt 与网站服务条款，避免封禁与法律风险
- 设置恰当的 User-Agent、限速、并发控制、随机延迟与重试策略
- 如抓取需登录或付费内容，先确认合法性与授权
- 对敏感数据（如个人信息、API Key）加密存储并限制访问

## 技术栈建议（可替换）
- 爬虫：requests/httpx + BeautifulSoup/lxml/playwright（需 JS 支持）
- 存储：文件系统 + SQLite/PostgreSQL，向量搜索：FAISS/Milvus
- Embeddings：OpenAI/HuggingFace/本地模型
- Task/Agent：简单脚本 + APScheduler；复杂可考虑 Temporal/Prefect
- 部署：Docker + GitHub Actions/GitLab CI

## 示例命令
- 初始化：`python cli.py --task init --config config.example.yml`
- 手动抓取：`python cli.py --task crawl --target example_finance`
- 生成报告：`python cli.py --task report --date 2025-11-01`
- Docker 运行：`docker run --rm finance-agent --task init --config config.example.yml`

## 里程碑与验收（建议）
- 里程碑 1（1 周）：完成 A1-A4，能连续抓取并解析样本数据
- 里程碑 2（2 周）：完成 A5 + B1，自动定时生成报告并记录日志
- 里程碑 3（3 周）：完成 C1-C2，支持基于向量的查询与 Agent 工作流

## 贡献指南（简短）
- 使用分支模型（feature/*），每个大功能配简要 PR 描述与验收标准
- 编写单元测试并保证主要功能有基本覆盖
- 在提交前更新 README 的任务状态与备注
