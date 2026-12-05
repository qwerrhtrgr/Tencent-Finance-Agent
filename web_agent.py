import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
load_dotenv()


# --- 强力清洗 API Key，剔除所有非 ASCII 字符 ---
raw_key = os.getenv("DEEPSEEK_API_KEY", "")
if raw_key:
    # 强制只保留 ASCII 字符，过滤掉中文、全角符号、零宽空格等
    cleaned_key = raw_key.encode("ascii", errors="ignore").decode("ascii")
    os.environ["DEEPSEEK_API_KEY"] = cleaned_key
else:
    os.environ["TAVILY_API_KEY"] = "你的Tavily_API_KEY"  

# 配置镜像防止下载超时
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

# --- 1. 网页基本设置 ---
st.set_page_config(page_title="腾讯财报智能助理", page_icon="🤖")
st.title("🤖 腾讯财报智能分析助手")
st.markdown("基于 LangGraph + RAG 打造，支持查询腾讯财报与计算。")

# --- 2. 缓存模型加载 ---
@st.cache_resource
def load_agent():
    llm = ChatOpenAI(
        model="deepseek-chat",
        api_key=os.getenv("DEEPSEEK_API_KEY"),  # <--- ⚠️ 务必替换成你的 Key！
        base_url="https://api.deepseek.com"
    )

    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-zh-v1.5")
    
    # 确保你的文件夹里有 tencent_financials.txt 这个文件
    loader = TextLoader("tencent_financials.txt", encoding="utf-8")
    docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=10)
    splits = text_splitter.split_documents(docs)
    vectorstore = FAISS.from_documents(splits, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

    @tool
    def search_internal_report(query: str) -> str:
        """查询腾讯控股（Tencent）的财报、营收、利润、CEO马化腾等信息。"""
        docs = retriever.invoke(query)
        return "\n".join([doc.page_content for doc in docs])

    @tool
    def calculate(expression: str) -> str:
        """计算数学表达式，例如 '3 * 5'。"""
        try:
            return str(eval(expression))
        except Exception as e:
            return f"计算出错: {e}"

    tools = [calculate, search_internal_report]
    return create_react_agent(llm, tools)

# 加载 Agent
agent = load_agent()

# --- 3. 初始化聊天历史记录 ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# 渲染历史对话
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 4. 处理用户输入 (流式输出) ---
if prompt := st.chat_input("请输入你的问题，比如：腾讯2025年营收多少？帮我算下除以4是多少"):
    # 1. 把用户的话显示在界面上
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. 调用 Agent，使用 stream 实现流式输出
    with st.chat_message("assistant"):
        events = agent.stream(
            {"messages": [("user", prompt)]},
            stream_mode="values"
        )
        
        def generate_chunks():
            for event in events:
                message = event["messages"][-1]
                if isinstance(message.content, str) and message.type == "ai":
                    yield message.content
        
        answer = st.write_stream(generate_chunks())
    
    # 把 AI 的回复加入历史记录
    st.session_state.messages.append({"role": "assistant", "content": answer})
