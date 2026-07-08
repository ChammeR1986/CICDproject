# === ЭТАП 1: Базовый образ и установка зависимостей ===
FROM python:3.11-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# === ЭТАП 2: Запуск автотестов ===
# Этот этап выполнится во время сборки. Если тесты упадут, сборка остановится.
FROM base AS tester
RUN pytest -v

# === ЭТАП 3: Финальный образ для работы приложения ===
# Сюда мы попадем, только если ЭТАП 2 завершился успешно (PASSED)
FROM base AS final
ENTRYPOINT ["python", "salary_script.py"]
