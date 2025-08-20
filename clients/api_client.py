from locust.clients import HttpSession


class ApiClient(HttpSession):
    def __init__(self, base_url, request_event, *args, **kwargs):
        super().__init__(base_url=base_url, request_event=request_event, *args, **kwargs)
        self.headers['Authorization'] = 'Bearer YOUR_API_KEY'  # Замените на ключ

    def get_with_auth(self, url, **kwargs):
        return self.get(url, **kwargs)  # Кастомный метод
