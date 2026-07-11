from pydantic import BaseModel
from typing import Optional


class ChatMessage(BaseModel):
    sender: str
    receiver: str
    message: str


class GroupMessage(BaseModel):
    sender: str
    group_id: str
    message: str