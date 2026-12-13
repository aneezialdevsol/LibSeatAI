
from contextlib import asynccontextmanager
from queue import Queue
from threading import Thread
import asyncio
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


# Request Model
class BookingRequest(BaseModel):
    student_id: int
    seat_id: int


# Background Queue
booking_queue = Queue()


# Worker Function
def booking_worker():
    while True:
        booking = booking_queue.get()

        if booking is None:
            booking_queue.task_done()
            break

        try:
            # Simulate 300ms confirmation processing
            time.sleep(0.3)

            print(
                f"Booking processed: "
                f"Student {booking.student_id}, "
                f"Seat {booking.seat_id}"
            )

        except Exception as error:
            print(f"Worker error: {error}")

        finally:
            booking_queue.task_done()


# Start and Stop Worker
@asynccontextmanager
async def lifespan(app: FastAPI):
    worker = Thread(target=booking_worker, daemon=True)
    worker.start()

    yield

    booking_queue.put(None)
    worker.join(timeout=2)


# FastAPI Application
app = FastAPI(lifespan=lifespan)


# Version 1: Synchronous Booking
@app.post("/v1/bookings")
async def synchronous_booking(booking: BookingRequest):

    try:
        # Process confirmation inside the request
        await asyncio.sleep(0.3)

        return {
            "status": "confirmed",
            "student_id": booking.student_id,
            "seat_id": booking.seat_id
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# Version 2: Queue-Based Booking
@app.post("/v2/bookings")
def queued_booking(booking: BookingRequest):

    try:
        # Add booking to background queue
        booking_queue.put_nowait(booking)

        return {
            "status": "received"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
