from langchain_core.tools.retriever import create_retriever_tool
from retriever import retriever
from tavily_search import tavily_search
# 创建一个工具来检索文档
retriever_tool = create_retriever_tool(retriever=retriever, name="wiki_search", description="搜索维基百科")

tools = [tavily_search, retriever_tool]