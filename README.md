# 腾讯财报智能分析助手 (Tencent Finance Agent)

基于 LangGraph 与 RAG 架构打造的企业级财报分析 Agent。本项目旨在解决大模型在金融垂直领域应用时的“幻觉”问题，通过私有知识库检索和工具调用，提供精准的财务数据查询与计算能力。

## 🌟 核心功能
- **私有知识库检索 (RAG)**：精准检索本地腾讯财报数据，杜绝大模型胡编乱造。
- **多工具自主规划 (ReAct)**：Agent 能够自主拆解用户的复杂指令，自动调用计算器工具进行财务数据运算。
- **流式交互体验 (Streaming)**：基于 Streamlit 提供丝滑的打字机式对话体验。
- **工程安全防护**：使用 `.env` 与 `.gitignore` 实现 API Key 脱敏，保障密钥不泄露。

## 🛠️ 技术栈
- **核心框架**：Python, LangChain, LangGraph
- **大模型**：DeepSeek API (兼容 OpenAI 格式)
- **向量数据库**：FAISS, HuggingFace Embeddings (BAAI/bge-small-zh)
- **前端交互**：Streamlit

## 🚀 快速运行
1. 克隆本项目到本地。
2. 安装依赖：`pip install streamlit langchain langchain-openai langgraph langchain-community faiss-cpu sentence-transformers python-dotenv`
3. 在根目录下新建 `.env` 文件，填入你的密钥：`DEEPSEEK_API_KEY=sk-你的密钥`
4. 运行项目：`streamlit run web_agent.py`
