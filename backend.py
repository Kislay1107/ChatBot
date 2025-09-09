from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver
load_dotenv()

model = ChatOpenAI()
check_pointer = MemorySaver()

class ChatState(TypedDict):
    message : Annotated[List[BaseMessage], add_messages]
    
def chat_node(state : ChatState):
    response = model.invoke(state["message"])
    return {"message" : response}

graph = StateGraph(ChatState)

graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

workflow = graph.compile(checkpointer= check_pointer)


        
