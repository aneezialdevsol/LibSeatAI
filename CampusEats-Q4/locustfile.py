
from locust import HttpUser, task, constant
import json
import time


class PollingUser(HttpUser):
    wait_time = constant(2)

    @task
    def poll_status(self):
        with self.client.get(
            "/status?order_id=1",
            name="/status",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Polling request failed")
            else:
                data = response.json()
                if data.get("status") not in ["received", "cooking", "ready"]:
                    response.failure("Invalid order status")
                else:
                    response.success()


class SSEUser(HttpUser):
    wait_time = constant(2)

    @task
    def receive_updates(self):
        with self.client.get(
            "/stream?order_id=1",
            name="/stream connection",
            stream=True,
            timeout=(5, 10),
            catch_response=True
        ) as response:

            if response.status_code != 200:
                response.failure("SSE connection failed")
                return

            events_seen = 0
            start = time.monotonic()

            try:
                for line in response.iter_lines():
                    if line and line.startswith(b"data: "):
                        data = json.loads(line[6:].decode())
                        staleness = max(
                            0,
                            (time.time() - data["updated_at"]) * 1000
                        )

                        self.environment.events.request.fire(
                            request_type="SSE",
                            name="/stream event staleness",
                            response_time=staleness,
                            response_length=len(line),
                            exception=None,
                            context={}
                        )

                        events_seen += 1

                        if events_seen >= 3:
                            break

                    if time.monotonic() - start >= 8:
                        break

                if events_seen:
                    response.success()
                else:
                    response.failure("No SSE events received")

            except Exception as error:
                response.failure(str(error))
