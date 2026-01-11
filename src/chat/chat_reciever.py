"""
chat_reciever.py

Minimal WebSocket server that receives JSON messages where the `data` field
may be gzip-compressed. Only the `data` field is decompressed; the envelope
remains plain JSON.

Environment variables:
  WS_ADDR (default: 127.0.0.1)
  WS_PORT (default: 9000)
"""

import os, sys
sys.path[0] = os.getcwd()

import asyncio
import websockets
import json, gzip, base64


# -----------------------------------------------------------------------------
# Configuration (via environment variables)
# -----------------------------------------------------------------------------

WS_ADDR = os.getenv("WS_ADDR", "127.0.0.1")
WS_PORT = int(os.getenv("WS_PORT", "9000"))


# -----------------------------------------------------------------------------
# Data handling
# -----------------------------------------------------------------------------

def handle_data(obj):
    # Loads data part
    data = json.loads(obj["data"])

    print("Recieved form: "+ data["provider"])

    # Converts compressed data into usable json object
    compressed = base64.b64decode(data["content"])
    decompressed = gzip.decompress(compressed)
    content = decompressed.decode("utf-8")
    exchange_obj = json.loads(content)

    # Associate to conversation and parent -> form a tree

    with open("chat.txt","w") as f:
        f.write(content)

# -----------------------------------------------------------------------------
# WebSocket handler
# -----------------------------------------------------------------------------

async def handler(ws):
    """
    Handles incoming messages from the "interceptor" chrome extension.
    Has a control protcol "CTRL" or "DATA" protocol to handle data differently.
    When data is recieved passes lets the data handler deal with it.
    """
    async for raw_msg in ws:
        # Determines messaging metadata like its type and tabId
        obj = json.loads(raw_msg)

        if obj.get("type") == "DATA":
            handle_data(obj)
        else:
            print("CTRL:", obj.get("data"))

# -----------------------------------------------------------------------------
# Server lifecycle
# -----------------------------------------------------------------------------

async def main():
    """
    Start the WebSocket server and run indefinitely.
    """

    print(f"Starting WebSocket server on ws://{WS_ADDR}:{WS_PORT}")
    async with websockets.serve(handler, WS_ADDR, WS_PORT):
        await asyncio.Future()  # run forever


# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())
