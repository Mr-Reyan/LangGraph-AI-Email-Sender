from langgraph.types import interrupt
from state import EmailState

def human_review(state: EmailState):


    print("EMAIL: ")
    print(state['email'])
    decision = interrupt({
        "message": "Please review this email",
        "email": state["email"]
    })

    if decision["decision"] == "approve":
        return {
            "approved": True
        }

    return {
        "approved": False,
        "feedback": decision["feedback"]
    }