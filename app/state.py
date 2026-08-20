
from typing import TypedDict


class EmailState(TypedDict):
    request: str
    email: str
    recipient: str
    approved: bool
    feedback: str | None