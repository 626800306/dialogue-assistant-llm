from langchain_classic.agents import AgentExecutor
from langchain_classic.agents import create_tool_calling_agent
from llm import llm
from retriever import tools
from langchain_core.prompts import ChatPromptTemplate


prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("placeholder", "{chat_history}"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 现在，我们可以使用LLM、提示和工具初始化Agent。
# Agent负责接收输入并决定采取什么行动。关键的是，Agent不执行这些操作-这是由AgentExecutor（下一步）完成的
# 创建Agent对象
agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=prompt)
# 创建AgentExecutor对象
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
response = agent_executor.invoke({"input": "猫有什么特征？"})
print(response)
