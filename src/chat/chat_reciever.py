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
import json, gzip, base64, re
import logging, datetime
logger = logging.getLogger(__name__)

from src.utils.load import load_json
from src.utils.store import store_json, store_file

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
    data = obj["data"]
    provider = data["provider"]

    exchange_obj = None
    decompStat = False
    try:
        # Converts compressed data into usable json object
        compressed = base64.b64decode(data["content"])
        decompressed = gzip.decompress(compressed)
        text = decompressed.decode("utf-8")
        decompStat = True
        
        content = re.sub(r"\\\"","\"", text)
        content = re.sub(r"\\{2,}", r"\\", content)[1:-1]
        exchange_obj = json.loads(content)
    except:
        reason = "parse" if decompStat else "decompress"
        logger.error(f"[{datetime.datetime.now()}]({provider}) Failed to {reason}: "+ obj["data"])
        return
    
    logger.info(f"[{datetime.datetime.now()}]({provider}) Successfully recieved exchange.")

    match provider:
        case "chatgpt":
            handle_chatgpt(exchange_obj)
        case "deepseek":
            print("deepseek handling not implemented.")
        case "gemini":
            print("Gemini handling not implemented.")
        case _:
            print("Unkown Provider: "+provider)


def handle_chatgpt(exchange):
    """
    Accepts the exchange captured and formats and stores it in "./store/convo/"
    
    :param exchange: Object containing: Question, Awnser, Timestamp, MessageId, ParentMessageId, ConvoId
    """
    # Create path if doesnt exist
    path = "./store/convo/chatgpt/" + exchange["convoId"] + "/"
    if not os.path.exists(path):
        os.makedirs(path)

    # Try to open previous tree
    tree = None
    try:
        tree = load_json(path, "tree.json")
    except:
        tree = {}

    tree[exchange["messageId"]] = {
        "parent": exchange.get("parentMessageId","./"), # If no parent given declare as root
        "question": exchange["request"],
        "timestamp": exchange["timestamp"] 
    }

    # Store tree
    store_json(path, "tree.json", tree)

    # Store awnser
    unicode_removed = re.sub(r"\\u[0-9a-fA-F]{4}", "", exchange["response"])
    newlined_result = re.sub(r"\\n", "\n",unicode_removed)

    filename = exchange["messageId"]+".txt"

    try:
        store_file(path, filename, newlined_result)
        logger.info("Successfully wrote: "+ filename)
    except Exception as e:
        logger.error("Couldnt write to: " + filename + " because of: " + e)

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
    Setup Logging.
    Start the WebSocket server and run indefinitely.
    """
    filename =  datetime.datetime.now().strftime("%d-%m-%Y") +".txt" 
    path = "./store/logs/chat_recieve/"
    if not os.path.exists(path): 
        os.makedirs(path)

    logging.basicConfig(filename=path + filename, level=logging.INFO)

    print(f"Starting WebSocket server on ws://{WS_ADDR}:{WS_PORT}")
    async with websockets.serve(handler, WS_ADDR, WS_PORT):
        await asyncio.Future()  # run forever


# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())
