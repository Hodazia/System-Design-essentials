'''
code a simple chat application, where a user can send a message to another user, via websockets
and then extend it for group messages also, code via ws, fastapi, pydantic , and other useful libraries

One-to-one chat using WebSockets
Store active connections
Send messages to a particular user
Add persistence
Add acknowledgements
Extend to group chat
Scale using Redis Pub/Sub


'''


import uvicorn 
from fastapi import FastAPI
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

from manager import ConnectionManager
from schemas import ChatMessage, GroupMessage

app = FastAPI()

manager = ConnectionManager()
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    user_id: str
):

    await manager.connect(user_id, websocket)

    try:

        while True:

            data = await websocket.receive_json()

            msg = ChatMessage(**data)

            await manager.send_personal_message(
                receiver=msg.receiver,
                message=f"{msg.sender}: {msg.message}"
            )

    except WebSocketDisconnect:

        manager.disconnect(user_id)


@app.post("/join/{group_id}/{user_id}")
async def join_group(
    group_id: str,
    user_id: str
):

    manager.join_group(user_id, group_id)

    return {"status": "joined"}

@app.websocket("/group/{user_id}")
async def group_chat(
    websocket: WebSocket,
    user_id: str
):

    await manager.connect(user_id, websocket)

    try:

        while True:

            data = await websocket.receive_json()

            msg = GroupMessage(**data)

            await manager.send_group_message(
                group_id=msg.group_id,
                sender=msg.sender,
                message=f"{msg.sender}: {msg.message}"
            )

    except WebSocketDisconnect:

        manager.disconnect(user_id)

if __name__ == "__main__":    
    uvicorn.run(app, host="0.0.0.0", port=8000)