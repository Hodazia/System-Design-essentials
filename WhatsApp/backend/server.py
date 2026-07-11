import asyncio
from websockets.asyncio.server import serve

# This handler manages individual client connections
async def echo(websocket):
    async for message in websocket:
        print(f"Received from client: {message}")
        await websocket.send(f"Echo: {message}")

async def main():
    # Start the server on localhost port 8765
    async with serve(echo, "localhost", 8765) as server:
        print("WebSocket server started on ws://localhost:8765")
        await server.serve_forever() # Keep running indefinitely

if __name__ == "__main__":
    asyncio.run(main())
