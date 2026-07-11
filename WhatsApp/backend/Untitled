import asyncio
from websockets.asyncio.client import connect

async def hello():
    uri = "ws://localhost:8765"
    async with connect(uri) as websocket:
        message = "Hello World!"
        print(f"Sending to server: {message}")
        await websocket.send(message)

        # Wait for the server response
        response = await websocket.recv()
        print(f"Received from server: {response}")

if __name__ == "__main__":
    asyncio.run(hello())
