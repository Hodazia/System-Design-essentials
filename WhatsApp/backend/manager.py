from fastapi import WebSocket
from collections import defaultdict


class ConnectionManager:

    def __init__(self):

        # user_id -> websocket

        self.active_connections: dict[str, WebSocket] = {}

        # group_id -> list of websockets

        self.groups = defaultdict(set)

    async def connect(self, user_id: str, websocket: WebSocket):

        await websocket.accept()

        self.active_connections[user_id] = websocket

    def disconnect(self, user_id: str):

        self.active_connections.pop(user_id, None)

        # Remove user from every group

        for users in self.groups.values():
            users.discard(user_id)

    async def send_personal_message(
        self,
        receiver: str,
        message: str
    ):
        # the receiver is an id,
        websocket = self.active_connections.get(receiver)

        if websocket:
            await websocket.send_text(message)

    def join_group(
        self,
        user_id: str,
        group_id: str
    ):

        self.groups[group_id].add(user_id)

    async def send_group_message(
        self,
        group_id: str,
        sender: str,
        message: str
    ):
        # find all the members of the group ,
        users = self.groups[group_id]

        for user in users:

            if user == sender:
                continue

            websocket = self.active_connections.get(user)

            if websocket:
                await websocket.send_text(message)