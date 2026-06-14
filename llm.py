# 导包
import os
import dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from retriever import tools
dotenv.load_dotenv()
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
# 初始化大模型
llm = ChatOpenAI(model="gpt-4o-mini")
# 模型绑定工具
model_with_tools = llm.bind_tools(tools)
# 根据输入自动调用模型
# messages = [HumanMessage(content="猫有什么特征？")]
# response = model_with_tools.invoke(messages)
# print(f"ContentString:{response.content}")
# print(f"tools_calls:{response.tool_calls}")
