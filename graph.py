from langgraph.graph import START,END,StateGraph,MessagesState
from langgraph.prebuilt import ToolNode,tools_condition
from langgraph.checkpoint.memory import InMemorySaver

from nodes import chatbot_node
from tools import get_weather

builder = StateGraph(MessagesState)

builder.add_node("chatbot",chatbot_node)
builder.add_node("tools",ToolNode([get_weather]))

builder.add_edge(START,"chatbot")
builder.add_conditional_edges("chatbot",tools_condition)
builder.add_edge("tools","chatbot")

memory = InMemorySaver()

graph = builder.compile(
    checkpointer=memory
)