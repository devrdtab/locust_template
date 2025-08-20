from locust import HttpUser, env
from locust import events
from scenarios.ui import UiUser
from scenarios.api import ApiUser
from common.shapes import CustomLoadShape

from common.config import HOST

# Устанавливаем глобальный хост для веб-интерфейса
env.Environment.host = HOST

# Опционально: задайте форму нагрузки в коде (для запуска через:
# ./scripts/run_local.sh  # Локально с веб-интерфейсом
# ./scripts/run_headless.sh  # Headless-режим )
# load_shape = CustomLoadShape

# Логирование ошибок:
@events.request_failure.add_listener
def on_request_failure(request_type, name, response_time, response_length, exception, **kwargs):
    print(f"Failed request: {name}, Type: {request_type}, Error: {exception}")