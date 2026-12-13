# LibSeat – AI-Driven Code Generation and Performance Testing

## Project Description
LibSeat is a university library seat-booking application developed using FastAPI.

This project implements two booking endpoint variants:

1. Synchronous Booking (`/v1/bookings`)
2. Queue-Based Booking (`/v2/bookings`)

## Technologies Used
- Python
- FastAPI
- Uvicorn
- Pydantic
- Locust
- Python Queue and Threading

## Project Requirements
- Python installed
- Internet connection for installing dependencies

## Installation

Install dependencies:

```bash
pip install fastapi uvicorn locust
```

## Run the FastAPI Application

```bash
uvicorn app:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Run Performance Tests

Start Locust for synchronous booking:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 SyncBookingUser
```

Start Locust for queue-based booking:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 QueueBookingUser
```

Open Locust dashboard:

```text
http://localhost:8089
```

## Testing Configuration

| Test | Users | Spawn Rate |
|---|---:|---:|
| V1 Synchronous | 100 | 10 |
| V1 Synchronous | 200 | 10 |
| V2 Queue-Based | 100 | 10 |
| V2 Queue-Based | 200 | 10 |

Wait time: 1–3 seconds.

## Performance Results

| Variant | Users | p95 Response Time | Failures |
|---|---:|---:|---:|
| V1 | 100 | 350 ms | 0 |
| V1 | 200 | 1200 ms | 0 |
| V2 | 100 | 66 ms | 0 |
| V2 | 200 | 450 ms | 0 |

Note: V2 response time measures queue acceptance, not completion of background booking processing.

## Conclusion

The queue-based endpoint achieved the p95 HTTP response-time target in both tests. However, additional work is required to ensure persistent queue storage, reliable processing and duplicate-seat prevention.

## AI Tool Information

AI Tool: ChatGPT  
Model: GPT-6

AI assistance was used for code generation, Locust test generation and performance analysis.
