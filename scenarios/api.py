from locust import User, task, constant
from common.config import HOST
from clients.api_client import ApiClient
import json


class ApiUser(User):
    weight = 1
    host = HOST
    client = ApiClient
    wait_time = constant(3)  # Пауза короче для API (3 секунды)

    @task(2)
    def get_api_data(self):
        with self.client.get("/api/data", name="API: Get Data", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"API GET failed with status {response.status_code}")
            else:
                try:
                    data = response.json()
                    if not data.get("key"):
                        response.failure("No 'key' in API response")
                except json.JSONDecodeError:
                    response.failure("Invalid JSON in API response")

    @task(1)
    def post_api_data(self):
        payload = {"key": "value"}
        with self.client.post("/api/data", json=payload, name="API: Post Data", catch_response=True) as response:
            if response.status_code != 201:
                response.failure(f"API POST failed with status {response.status_code}")

    # NEW
    @task(1)
    def get_users_with_delay(self):
        with self.client.get("/api/users?delay=3", name="API: Get Users with Delay", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"API Get Users with Delay failed with status {response.status_code}")
            elif response.elapsed.total_seconds() > 5:
                response.failure(f"Response too slow: {response.elapsed.total_seconds()}s")
