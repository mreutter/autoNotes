"""
chat_reciever.py

Minimal WebSocket server that receives JSON messages where the `data` field
may be gzip-compressed. Only the `data` field is decompressed; the envelope
remains plain JSON.

Environment variables:
  WS_ADDR (default: 127.0.0.1)
  WS_PORT (default: 9000)
"""

import asyncio
import json
import gzip
import os
import websockets
from typing import Any, Dict


# -----------------------------------------------------------------------------
# Configuration (via environment variables)
# -----------------------------------------------------------------------------

WS_ADDR = os.getenv("WS_ADDR", "127.0.0.1")
WS_PORT = int(os.getenv("WS_PORT", "9000"))


# -----------------------------------------------------------------------------
# Data handling
# -----------------------------------------------------------------------------

def handle_data(obj: Dict[str, Any]) -> None:
    """
    Handle DATA-type messages.
    Intended for communication / coordination with an orchestrator.
    """
    print("TAB:", obj.get("tab"))
    print("MSG:", obj.get("data"))


# -----------------------------------------------------------------------------
# WebSocket handler
# -----------------------------------------------------------------------------

async def handler(ws: websockets.WebSocketServerProtocol) -> None:
    """
    Main WebSocket connection handler.
    Expects incoming messages to be JSON.
    If obj["data"] is gzip-compressed bytes, it will be decompressed.
    """
    async for raw_msg in ws:
        # Step 1: Parse the outer JSON envelope (never gzip this)
        obj = json.loads(raw_msg)

        # Step 2: Decompress ONLY the data field if it is bytes
        # (control metadata remains untouched)
        if isinstance(obj.get("data"), (bytes, bytearray)):
            obj["data"] = gzip.decompress(obj["data"]).decode("utf-8")

        # Step 3: Route message by type
        if obj.get("type") == "DATA":
            handle_data(obj)
        else:
            print("CTRL:", obj.get("data"))

        # Optional response hook (unchanged / intentionally unused)
        # await ws.send(json.dumps(...))


# -----------------------------------------------------------------------------
# Server lifecycle
# -----------------------------------------------------------------------------

async def main() -> None:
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
