from locust import HttpUser, task, constant
from common.config import HOST


class UiUser(HttpUser):  # UiUser это 1 пользователь
    weight = 2  # UI-пользователи в 2 раза чаще
    host = HOST
    wait_time = constant(5)  # Указывает, что пользователь делает паузу ровно 5 секунд между выполнением задач (запросов).

    # wait_time = between(2, 8)  # Случайная пауза от 2 до 8 секунд

    @task(3)  # Часто: заход на главную
    def visit_homepage(self):
        # Просто заходит GET на главную страницу:
        # self.client.get("/", name="Site Homepage")
        # Проверка (Это пометит запрос как неуспешный, если статус не 200):
        with self.client.get("/", name="UI: Homepage", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"UI Homepage failed with status {response.status_code}")

    @task(1)  # Реже: заход на /about
    def visit_about(self):
        with self.client.get("/about", name="UI: About Page", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"UI About failed with status {response.status_code}")


    # NEW
    @task(2)
    def visit_contact(self):
        with self.client.get("/contact", name="UI: Contact Page", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"UI Contact failed with status {response.status_code}")