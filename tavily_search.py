import os
import dotenv
# from langchain_community.toolsbak.tavily_search import TavilySearchResults
from langchain_tavily import TavilySearch
dotenv.load_dotenv()
# 定义tavily密钥
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")
tavily_search = TavilySearch(max_results=1)
# res = tavily_search.invoke("今天郑州天气怎么样？")
# print(res)