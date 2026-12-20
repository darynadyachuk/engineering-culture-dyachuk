# Відкат 0.1.1 на 0.1.0

## Що сталось

Команда запуску 0.1.1 о 16:04:17:
docker run --rm -p 8000:8000 ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.1

Останні рядки логу:
  File "/app/src/app/config.py", line 42, in lifespan
    raise RuntimeError(
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.

ERROR:    Application startup failed. Exiting.

## Як зрозуміли

Причину стало видно одразу за 5 секунд з рядка логу:
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.

## Що зробили

Запустили попередню стабільну версію v0.1.0:
docker run --rm -p 8000:8000 ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.0

Перевірили здоров'я сервісу:
curl http://127.0.0.1:8000/health
Відповідь: {"status":"ok","version":"0.1.0"}

Час від першого запуску 0.1.1 до зеленого /health на 0.1.0: близько 2 хвилин.

## Що далі

Образ v0.1.1 сам по собі справний і запускається правильно з переданою змінною оточення APP_ENV:
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.1

У README.md залишено перевірену команду запуску v0.1.0 (працює без додаткових змінних).

## Що зробили б інакше

- У release notes версії 0.1.1 варто було явно виділити, що це breaking change для конфігурації (потрібен -e APP_ENV=...).
- Додати smoke-тест запуску самого Docker-контейнера у CI перед злиттям або публікацією тегу, оскільки unit-тести не піднімають lifespan FastAPI.
