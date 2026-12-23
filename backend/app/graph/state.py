from typing import TypedDict


class TravelState(TypedDict, total=False):
    user_request: str
    response: str
