# 智扫通机器人智能客服

一个面向扫地机器人、扫拖一体机器人场景的智能客服示例项目。项目使用 Streamlit 提供聊天界面，基于 LangChain / LangGraph 构建 ReAct Agent，并结合 Chroma 向量库实现本地知识库问答、故障排查、保养建议和个人使用报告生成。

## 功能特性

- 智能客服对话：通过 Streamlit 提供类 ChatGPT 的聊天交互。
- RAG 知识库问答：从 `data` 目录中的 PDF/TXT 资料检索扫地机器人常见问题、故障处理、维护保养、选购指南等内容。
- ReAct 工具调用：Agent 可按需调用知识库检索、天气、用户位置、用户 ID、月份、外部使用记录等工具。
- 报告生成：识别用户的报告类需求后，动态切换报告提示词，并结合 `data/external/records.csv` 生成个人使用情况报告。
- 持久化向量库：使用 Chroma 将知识文档切分、向量化并保存到 `chroma_db`。
- 日志记录：工具调用、模型调用前状态和异常信息会写入 `logs`。

## 项目结构

```text
.
├── app.py                         # Streamlit 聊天入口
├── agent/
│   ├── react_agent.py             # ReAct Agent 初始化与流式执行
│   └── tools/
│       ├── agent_tools.py         # Agent 可调用工具
│       └── middleware.py          # 工具监控、模型调用日志、动态提示词切换
├── config/
│   ├── agent.yml                  # 外部数据配置
│   ├── chroma.yml                 # Chroma 与知识库切分配置
│   ├── prompts.yml                # Prompt 文件路径配置
│   └── rag.yml                    # 对话模型与 Embedding 模型配置
├── data/
│   ├── external/records.csv       # 用户使用记录示例数据
│   └── *.txt / *.pdf              # 知识库原始资料
├── model/
│   └── factory.py                 # 通义千问对话模型与 DashScope Embedding 工厂
├── prompts/
│   ├── main_prompt.txt            # 主 Agent 系统提示词
│   ├── rag_summarize.txt          # RAG 总结提示词
│   └── report_prompt.txt          # 报告生成提示词
├── rag/
│   ├── rag_service.py             # 检索增强生成链
│   └── vector_store.py            # 文档加载、切分与 Chroma 写入
├── utils/                         # 配置、日志、路径、文件加载等工具
├── chroma_db/                     # Chroma 持久化目录
├── logs/                          # 运行日志目录
└── md5.text                       # 已入库文档的 MD5 记录
```

## 环境要求

- Python 3.10+
- 可访问通义千问 / DashScope 服务的 API Key
- 推荐使用虚拟环境管理依赖

项目当前未提供 `requirements.txt`，可先按下面命令安装依赖：

```bash
python -m pip install --upgrade pip
python -m pip install streamlit pyyaml dashscope pypdf langchain langchain-core langchain-community langchain-chroma langchain-text-splitters langgraph
```

## 环境变量

`model/factory.py` 使用 `ChatTongyi` 和 `DashScopeEmbeddings`，运行前需要配置 DashScope API Key。

PowerShell：

```powershell
$env:DASHSCOPE_API_KEY = "your_dashscope_api_key"
```

macOS / Linux：

```bash
export DASHSCOPE_API_KEY="your_dashscope_api_key"
```

## 快速开始

1. 安装依赖并配置环境变量。

2. 初始化或更新本地知识库：

```bash
python -m rag.vector_store
```

该命令会读取 `config/chroma.yml` 中的配置，从 `data` 目录加载允许类型的知识文件，切分后写入 `chroma_db`。已处理过的文件会通过 `md5.text` 跳过，避免重复入库。

3. 启动智能客服：

```bash
streamlit run app.py
```

浏览器打开 Streamlit 给出的本地地址后即可开始对话。

## 示例问题

```text
小户型适合哪种扫地机器人？
扫地机器人经常迷路怎么办？
我所在地区湿度比较高，扫拖机器人应该怎么保养？
帮我生成本月的扫地机器人使用报告。
查询一下我的 2025-06 使用记录。
```

## 核心流程

```mermaid
flowchart TD
    A["用户在 Streamlit 输入问题"] --> B["ReactAgent 接收问题"]
    B --> C{"是否需要工具"}
    C -->|知识库问题| D["rag_summarize 检索 Chroma"]
    C -->|环境相关问题| E["获取位置 / 天气"]
    C -->|报告类问题| F["获取用户 ID / 月份 / 外部记录"]
    D --> G["模型整合回答"]
    E --> G
    F --> H["动态切换 report_prompt"]
    H --> G
    G --> I["Streamlit 流式展示回答"]
```

## 配置说明

### `config/rag.yml`

```yaml
chat_model_name: qwen3-max
embedding_model_name: text-embedding-v4
```

用于配置对话模型和 Embedding 模型。

### `config/chroma.yml`

```yaml
collection_name: agent
persist_directory: chroma_db
k: 3
data_path: data
md5_hex_store: md5.text
allow_knowledge_file_type: ["pdf", "txt"]
chunk_size: 200
chunk_overlap: 20
```

用于配置 Chroma 集合、持久化目录、检索返回数量、知识文件目录、文档类型白名单和文本切分参数。

### `config/prompts.yml`

用于声明主提示词、RAG 总结提示词和报告提示词的文件路径。

### `config/agent.yml`

用于声明外部结构化数据路径，当前默认读取：

```yaml
external_data_path: data/external/records.csv
```

## 工具说明

Agent 当前内置以下工具：

- `rag_summarize`：从向量知识库检索并总结专业资料。
- `get_weather`：返回指定城市的天气信息。
- `get_user_location`：返回用户所在城市。
- `get_user_id`：返回当前用户 ID。
- `get_current_month`：返回当前月份。
- `fetch_external_data`：按用户 ID 与月份查询使用记录。
- `fill_context_for_report`：报告生成前置工具，用于触发中间件切换报告上下文。

其中 `get_weather`、`get_user_location`、`get_user_id`、`get_current_month` 当前是演示实现，生产环境可替换为真实定位、天气、用户系统和时间服务。

## 知识库维护

新增知识资料时，将 `.txt` 或 `.pdf` 文件放入 `data` 目录，然后执行：

```bash
python -m rag.vector_store
```

如果知识文件内容发生变化，系统会根据 MD5 判断是否需要重新入库。若需要完全重建知识库，可在备份后清理 `chroma_db` 和 `md5.text`，再重新执行初始化命令。

## 日志

运行日志默认写入 `logs/agent_YYYY-MM-DD.log`，包括：

- 工具名称与参数
- 工具调用成功或失败状态
- 模型调用前的消息数量和最后一条消息
- 知识库加载过程中的成功、跳过和异常信息

## 常见问题

### 1. 启动时报 DashScope 或模型鉴权错误

检查是否已配置 `DASHSCOPE_API_KEY`，并确认当前终端会话可以读取该环境变量。

### 2. RAG 检索不到新增资料

确认文件后缀是否在 `allow_knowledge_file_type` 中，并重新执行：

```bash
python -m rag.vector_store
```

### 3. 中文资料读取乱码

项目默认按 UTF-8 读取文本、配置和提示词文件，请确保新增的 `.txt`、`.yml`、`.csv` 文件使用 UTF-8 编码。

### 4. 报告没有按预期生成

报告类需求依赖主提示词中的固定流程：获取用户 ID、获取月份、调用 `fill_context_for_report`、再调用 `fetch_external_data`。如果修改了提示词，需要保留该流程约束。

## 开发建议

- 将当前依赖整理为 `requirements.txt`，方便环境复现。
- 将演示工具替换为真实业务服务，例如天气 API、用户中心、设备使用记录接口。
- 为 `rag.vector_store`、`rag.rag_service` 和工具调用补充单元测试。
- 生产部署时建议不要提交 `logs`、`chroma_db`、`__pycache__` 等运行生成文件。
