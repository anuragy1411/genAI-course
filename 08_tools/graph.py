from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import requests
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

todos=[]

@tool()
def add_todos(task: str):
    """adds the input to the DB"""
    todos.append(task)
    return True
    
@tool()
def get_todos():
    """return all the todos"""
    return todos

@tool()
def get_weather(city: str):
    """This tool returns the weather data of the given city."""
    url=f"https://wttr.in/{city}?format=%C+%t"
    response=requests.get(url)

    if response.status_code==200:
        return f"The weather in {city} is {response.text.strip()}."

    return f"Something went wrong with status {response.status_code}"

tools = [get_weather, get_todos, add_todos]
class State(TypedDict):
    messages: Annotated[list, add_messages]


llm = init_chat_model(model_provider="openai", model="gpt-4.1")
llm_with_tools=llm.bind_tools(tools)


def chatbot(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

tool_node=ToolNode(tools=tools)

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools",tool_node)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition
)
graph_builder.add_edge("tools","chatbot")

graph = graph_builder.compile()


def main():
    while True:
        user_query = input("> ")
        state = State(
            messages=[{"role": "user", "content": user_query}]
        )
    
        for event in graph.stream(state, stream_mode="values"):
            if "messages" in event:
                event["messages"][-1].pretty_print()


main()
