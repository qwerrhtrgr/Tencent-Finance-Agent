# 腾讯财报智能分析助手 (Tencent Finance Agent)

基于 LangGraph 与 RAG 架构打造的企业级财报分析 Agent。本项目旨在解决大模型在金融垂直领域应用时的“幻觉”问题，通过私有知识库检索、多工具协同与上下文记忆，提供精准的财务数据查询、计算与实时资讯获取能力。

## 🌟 核心功能
- **私有知识库检索 (RAG)**：精准检索本地 PDF 财报数据（支持真实复杂财报解析），杜绝大模型胡编乱造。
- **多工具自主规划 (ReAct)**：Agent 能够自主拆解用户的复合指令，自动调用计算器工具进行财务数据运算，或调用 Tavily 工具进行实时联网搜索。
- **上下文记忆机制 (Memory)**：支持多轮对话，Agent 能够记住历史聊天记录与提取过的数据，实现连贯的深度问答。
- **流式交互体验 (Streaming)**：基于 Streamlit 提供丝滑的打字机式对话体验与状态管理。
- **工程安全防护**：使用 `.env` 与 `.gitignore` 实现 API Key 脱敏，保障密钥不泄露。

## 🛠️ 技术栈
- **核心框架**：Python, LangChain, LangGraph
- **大模型**：DeepSeek API (兼容 OpenAI 格式)
- **向量数据库**：FAISS, HuggingFace Embeddings (BAAI/bge-small-zh)
- **联网搜索**：Tavily Search API
- **前端交互**：Streamlit

## 🚀 快速运行
1. 克隆本项目到本地。
2. 安装依赖：
   ```bash
   pip install streamlit langchain langchain-openai langgraph langchain-community faiss-cpu sentence-transformers python-dotenv pypdf tavily-python
`
