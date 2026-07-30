from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage
from langgraph.graph import MessagesState

from config import GEMINI_API_KEY,MODEL_NAME
from logger import logger
from tools import get_weather
from prompts import SYSTEM_PROMPT

llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    api_key = GEMINI_API_KEY,
    temperature = 0
)

llm_with_tools = llm.bind_tools(
    [get_weather]
)

def chatbot_node(state:MessagesState):
    """
    Main chatbot node
    """
    
    logger.info("Chatbot node started.")
    
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]
    
    response = llm_with_tools.invoke(messages)
    
    logger.info("Chatbot node finished")
    
    return {
        "messages":[response]
    }
    
    