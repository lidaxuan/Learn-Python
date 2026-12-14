from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, AIMessage
import operator

class AgentState(TypedDict):
    messages: list[Annotated[AnyMessage, operator.add]]
    # tools: list[Annotated[Any, "A list of tools"]]
    user_name: str
