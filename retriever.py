# 导包
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.tools.retriever import create_retriever_tool
from tavily_search import tavily_search
import os
import dotenv
# 加载环境变量
dotenv.load_dotenv()
# 配置base_url和api_key
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["USER_AGENT"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
# 初始化向量数据库
embed_model = OpenAIEmbeddings()
web_base_loader = WebBaseLoader(web_path="https://zh.wikipedia.org/wiki/%E7%8C%AB%22")
documents = web_base_loader.load()
print(f"文档个数：{len(documents)}")
recursive_character_text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=10)
texts = recursive_character_text_splitter.split_documents(documents)
for i, document in enumerate(texts):
    print(f"块：{i + 1}, 内容：{document.page_content}")
faiss = FAISS.from_documents(texts, embed_model)
retriever = faiss.as_retriever(search_kwargs={"k": 1})
# res = retriever.invoke("猫的特征是什么？")
# print(res)
# 创建工具、工具集
retriever_tool = create_retriever_tool(
    retriever=retriever,
    name="wiki_search",
    description="搜索维基百科"
)

tools = [tavily_search, retriever_tool]