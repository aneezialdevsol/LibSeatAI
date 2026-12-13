# CampusEats – Polling vs Server-Sent Events (SSE)

## Project Overview

CampusEats is a university cafeteria mobile pre-ordering system. This project evaluates two approaches for delivering real-time order status updates to students:

1. **Polling:** The client requests the order status from the server every 2 seconds.
2. **Server-Sent Events (SSE):** The server pushes order status updates to connected clients.

The required scenario is that students should see order status changes (received → cooking → ready) within 3 seconds.

## Objectives

- Implement a polling endpoint using FastAPI.
- Implement an SSE endpoint using FastAPI.
- Simulate status changes for 50 orders.
- Generate load tests using Locust.
- Compare both approaches at 50, 100 and 200 concurrent users.
- Evaluate response times, event staleness and failures.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Locust
- Python JSON and Time modules
- Server-Sent Events (SSE)

## Project Structure

```text
CampusEats-Q4/
│
├── app.py
├── locustfile.py
└── README.md
```

## Requirements

- Python installed
- pip package manager
- Locust
- FastAPI
- Uvicorn

## Installation

Install the required dependencies:

```bash
pip install fastapi uvicorn locust
```

## Running the Application

Start the FastAPI application:

```bash
uvicorn app:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## API Endpoints

### 1. Polling Endpoint

**Method:** GET

**Endpoint:**

```text
/status?order_id=1
```

The client requests the order status every 2 seconds.

Example response:

```json
{
  "order_id": 1,
  "status": "cooking",
  "updated_at": 1797170000.0
}
```

### 2. SSE Endpoint

**Method:** GET

**Endpoint:**

```text
/stream?order_id=1
```

The server sends status updates through a persistent HTTP connection.

Example SSE events:

```text
data: {"order_id": 1, "status": "cooking"}
data: {"order_id": 1, "status": "ready"}
```

The application simulates changes between:

- received
- cooking
- ready

## Load Testing with Locust

Locust is used to evaluate both endpoints under different concurrent user loads.

### Start Polling Tests

Run the following command:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 PollingUser
```

### Start SSE Tests

Run:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 SSEUser
```

If the default Locust port is already occupied, use:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 --web-port 8090 SSEUser
```

Open the Locust dashboard:

```text
http://localhost:8089
```

For the alternate port:

```text
http://localhost:8090
```

### Testing Configuration

| Configuration | Value |
|---|---:|
| Spawn rate | 10 users/second |
| Polling wait time | 2 seconds |
| User loads | 50, 100, 200 |
| Target update time | 3 seconds |

Both variants are tested separately using the same user loads and spawn rate.

## Performance Results

### Polling Results

The following values were recorded during Locust testing:

| Metric | 50 Users | 100 Users | 200 Users |
|---|---:|---:|---:|
| Requests | 360 | 900 | 1100 |
| Failures | 0 | 0 | 0 |
| Median (ms) | 18 | 19 | 23 |
| Percentile | p95: 140 | p96: 110 | p95: 130 |
| Average (ms) | 28.12 | 34.03 | 39.04 |
| Maximum (ms) | 180 | 233 | 219 |

**Note:** The 100-user test reported the 96th percentile, not the 95th percentile. HTTP response time is not the same as actual order-status staleness.

### SSE Results

SSE testing was prepared for 50, 100 and 200 users.

The numerical results for event staleness, requests and failures must be entered from the corresponding Locust screenshots. They are not reported here because verified figures are unavailable.

## Comparison

| Feature | Polling | SSE |
|---|---|---|
| Communication | Repeated requests | Server push |
| Update mechanism | Every 2 seconds | Event-based |
| Server workload | Repeated HTTP requests | Persistent connections |
| Implementation | Simple | More complex |
| Real-time updates | Depends on polling interval | Push-based |

## Conclusion

Polling is simple to implement and produced zero failed requests in the recorded tests. However, it generates repeated HTTP requests.

SSE provides a server-push mechanism that can deliver status changes without repeated client polling.

The final selection should be based on measured event staleness, failure statistics and performance under all tested user loads.

The 3-second requirement cannot be conclusively confirmed from HTTP response times alone.

## AI Tool Used

- Tool: ChatGPT
- Model: GPT-6
- Purpose: AI-assisted code generation, load-testing code preparation, debugging and performance analysis.

## Author

CampusEats – Software Construction and Development Assignment

