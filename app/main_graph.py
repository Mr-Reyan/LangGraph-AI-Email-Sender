
from state import EmailState
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import  Command
from uuid import uuid1

from tools.human_review import human_review
from tools.generate_email import generate_email
from tools.send_email import send_email


memory = InMemorySaver()
config = {
    "configurable": {
        "thread_id": str(uuid1())
    }
}
def route(state: EmailState):
    if state["approved"]:
        return "send_email"

    return "generate_email"

builder = StateGraph(EmailState)

builder.add_node("generate_email", generate_email)
builder.add_node("human_review", human_review)
builder.add_node("send_email", send_email)

builder.add_edge(START, "generate_email")
builder.add_edge("generate_email", "human_review")

builder.add_conditional_edges(
    "human_review",
    route,
    {
        "send_email": "send_email",
        "generate_email": "generate_email",
    }
)
builder.add_edge("send_email", END)

graph = builder.compile(
    checkpointer=memory
)

result = graph.invoke(
    {
        "request": "I need leave tomorrow from work because of a personal matter.",
        "email": "",
        "approved": False,
        "recipient": "iloveclashofclanalways@gmail.com",
    },
    config
)

print("PAUSED:")
print(result)

while True:

    q = str(input("Continue? (approve/reject)"))

    if q == "approve":
        result = graph.invoke(
            Command(resume={"decision": "approve"}),
            config
        )
        print("FINAL:")
        print(result)
        break
    elif(q=='reject'):
        feedback = str(input("Feedback: "))
        result = graph.invoke(Command(resume={
            "decision": "reject",
            "feedback": feedback
        }),config)
        print("REVIEW AGAIN:")
        print(result)
    else:
        print('Invalid response')

