from locust import LoadTestShape

# Конфигурация параметров нагрузки
TOTAL_USERS = 33  # Общее количество пользователей
SPAWN_INTERVAL = 3  # Время между появлением каждого нового пользователя (в секундах)
ACTIVE_DURATION = 360  # Время, которое все пользователи проводят на странице (в секундах)
RAMP_DOWN_DURATION = 60  # Время для постепенного завершения активности (в секундах)
PEAK_USERS = 50  # Пиковое количество пользователей для стресс-теста
PEAK_DURATION = 30  # Время пиковой нагрузки (в секундах)
INITIAL_USERS = 10  # Начальное количество пользователей, спавнящихся сразу
PAUSE_BETWEEN_PHASES = 30  # Пауза между фазами (в секундах)
MIN_USERS = 5  # Минимальное количество пользователей в конце теста
SPAWN_RATE_STEP = 0.1  # Шаг изменения частоты появления пользователей (users/s)

class CustomLoadShape(LoadTestShape):
    """
    Кастомная форма нагрузки для Locust:
    1. Начальный спавн: INITIAL_USERS появляются сразу.
    2. Основной спавн: достигается TOTAL_USERS с учетом INITIAL_USERS.
    3. Пауза: короткая пауза перед пиковой нагрузкой.
    4. Пик: PEAK_USERS активны в течение PEAK_DURATION.
    5. Активность: TOTAL_USERS активны в течение ACTIVE_DURATION.
    6. Снижение: постепенное уменьшение до MIN_USERS за RAMP_DOWN_DURATION.
    7. Завершение: тест останавливается или поддерживает MIN_USERS.
    """
    def tick(self):
        run_time = self.get_run_time()  # Текущее время теста в секундах

        # Вычисляем время спавна (для оставшихся пользователей после INITIAL_USERS)
        remaining_users = TOTAL_USERS - INITIAL_USERS
        spawn_time = remaining_users * SPAWN_INTERVAL
        spawn_rate = min(1 / SPAWN_INTERVAL + SPAWN_RATE_STEP, 1 / SPAWN_INTERVAL)  # Плавное увеличение spawn rate

        # Этап 1: Начальный спавн
        if run_time < 1:  # Первые секунды для моментального спавна INITIAL_USERS
            return (INITIAL_USERS, INITIAL_USERS)  # Моментальный спавн начальных пользователей

        # Этап 2: Основной спавн до TOTAL_USERS
        elif run_time < spawn_time + 1:
            return (TOTAL_USERS, spawn_rate)  # Спавн оставшихся пользователей

        # Этап 3: Пауза перед пиковой нагрузкой
        elif run_time < spawn_time + 1 + PAUSE_BETWEEN_PHASES:
            return (TOTAL_USERS, 0)  # Поддерживаем TOTAL_USERS без новых

        # Этап 4: Пиковая нагрузка
        elif run_time < spawn_time + 1 + PAUSE_BETWEEN_PHASES + PEAK_DURATION:
            return (PEAK_USERS, 1)  # Быстрый спавн до PEAK_USERS

        # Этап 5: Основная активность
        elif run_time < spawn_time + 1 + PAUSE_BETWEEN_PHASES + PEAK_DURATION + ACTIVE_DURATION:
            return (TOTAL_USERS, 0)  # Поддерживаем TOTAL_USERS

        # Этап 6: Постепенное снижение до MIN_USERS
        elif run_time < spawn_time + 1 + PAUSE_BETWEEN_PHASES + PEAK_DURATION + ACTIVE_DURATION + RAMP_DOWN_DURATION:
            return (MIN_USERS, 0)  # Снижаем до MIN_USERS

        # Этап 7: Завершение или поддержание минимальной нагрузки
        return None  # Завершаем тест (или можно вернуть (MIN_USERS, 0) для продолжения)