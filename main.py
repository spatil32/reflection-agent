from typing import List, Sequence
from dotenv import load_dotenv

from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, MessagesState, StateGraph

from chains import generate_chain, reflect_chain

load_dotenv()

REFLECT = "reflect"
GENERATE = "generate"


def generation_node(state: MessagesState):
    response = generate_chain.invoke({"messages": state["messages"]})
    return {"messages": [response]}


def reflection_node(state: MessagesState):
    res = reflect_chain.invoke({"messages": state["messages"]})
    return {"messages": [HumanMessage(content=res.content)]}


def should_continue(state: MessagesState):
    messages: Sequence[BaseMessage] = state["messages"]
    if len(messages) > 6:
        return END
    return REFLECT


builder = StateGraph(MessagesState)
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)
builder.set_entry_point(GENERATE)

builder.add_conditional_edges(
    GENERATE,
    should_continue,
    {
        END: END,
        REFLECT: REFLECT,
    },
)
builder.add_edge(REFLECT, GENERATE)

graph = builder.compile()
print(graph.get_graph().draw_mermaid())

if __name__ == "__main__":
    result = graph.invoke(
        {"messages": [HumanMessage(content="Write a short tweet about AI agents.")]}
    )
    for msg in result["messages"]:
        print(f"{msg.type}: {msg.content}\n")