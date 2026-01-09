import asyncio
import websockets
import json
import gzip

addr = "127.0.0.1"
port = 9000

def handleData(obj):
    # Communication & Coordination with Orchistrator
    print("TAB: "+str(obj["tab"]))
    print("MSG: "+str(obj["data"]))


async def handler(ws):
    async for cmpr in ws:
        msg = gzip.decompress(cmpr)
        obj = json.loads(msg)

        if(obj["type"] == "DATA"):
            handleData(obj) 
        else:
            print("CTRL: "+obj["data"])

        #await ws.send(json.dumps()) 

async def main():
    print(f"Starting WebSocket server on ws://{addr}:{port}")
    async with websockets.serve(handler, addr, port):
        await asyncio.Future()   # run forever

asyncio.run(main())
