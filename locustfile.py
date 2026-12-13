
from locust import HttpUser, task, between


# Version 1: Synchronous Booking
class SyncBookingUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def synchronous_booking(self):
        self.client.post(
            "/v1/bookings",
            json={
                "student_id": 101,
                "seat_id": 5
            },
            name="/v1/bookings"
        )


# Version 2: Queue-Based Booking
class QueueBookingUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def queued_booking(self):
        self.client.post(
            "/v2/bookings",
            json={
                "student_id": 101,
                "seat_id": 5
            },
            name="/v2/bookings"
        )
