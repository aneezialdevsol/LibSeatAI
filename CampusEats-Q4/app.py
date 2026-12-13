
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio
import json
import threading
import time

app = FastAPI()

orders = {i: "received" for i in range(1, 51)}
statuses = ["received", "cooking", "ready"]


def simulate_orders():
    step = 0
    while True:
        time.sleep(2)
        step = (step + 1) % 3
        for order_id in orders:
            orders[order_id] = statuses[step]


@app.on_event("startup")
def start_simulator():
    threading.Thread(target=simulate_orders, daemon=True).start()


@app.get("/status")
def get_status(order_id: int = 1):
    if order_id not in orders:
        return {"error": "Order not found"}
    return {"order_id": order_id, "status": orders[order_id]}


@app.get("/stream")
async def stream_status(order_id: int = 1):
    if order_id not in orders:
        return {"error": "Order not found"}

    async def event_generator():
        previous = None
        while True:
            current = orders[order_id]
            if current != previous:
                data = json.dumps({
                    "order_id": order_id,
                    "status": current
                })
                yield f"data: {data}\n\n"
                previous = current
            await asyncio.sleep(0.2)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"
    )
