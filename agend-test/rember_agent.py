from typing import TypedDict, List, Annotated
from langchain_core.messages import AnyMessage, BaseMessage
from langgraph.graph import add_messages

class AgentState(TypedDict):
    # 必须字段 对话历史
    messages: Annotated[List[BaseMessage], add_messages]
    user_name: str
    user_id: str


from langchain_core.messages import (
    AnyMessage,  #
    SystemMessage,
    HumanMessage,  # 用户
    AIMessage,  # ai 消息
    ToolMessage,  # 工具消息
)

messages1 = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Hello! How can I help you today?"),
    AIMessage(content="Hello! I can help you with a variety of tasks. What would you like assistance with?"),
    HumanMessage(content="I would like to know the weather in Boston."),
    AIMessage(content="The weather in Boston is currently sunny with a temperature of 72 degrees Fahrenheit."),
]

SystemMessage2 = [
    SystemMessage(content="你是一个助手"),
    HumanMessage(content="你好"),
    AIMessage(content="你好!有什么可以帮你?"),
    HumanMessage(content="天气怎么样?"),
    AIMessage(content="让我查询一下..."),
    ToolMessage(content="北京: 晴天", tool_call_id="call_123"),
    AIMessage(content="北京今天是晴天")
]
