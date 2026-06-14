from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from agent import agent_executor
store = {}
# 调取指定session_id对应的memory


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


agent_with_chat_history = RunnableWithMessageHistory(runnable=agent_executor,
                                                     get_session_history=get_session_history,
                                                     input_messages_key="input",
                                                     history_messages_key="chat_history")
response = agent_with_chat_history.invoke(input={"input": "Hi, 我的名字是Cyber，请介绍一下你自己"},
                                          config={"configurable": {"session_id": "123"}})
print(response)