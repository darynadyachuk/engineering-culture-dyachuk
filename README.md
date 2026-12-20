[![CI](https://github.com/darynadyachuk/engineering-culture-dyachuk/actions/workflows/ci.yml/badge.svg)](https://github.com/darynadyachuk/engineering-culture-dyachuk/actions/workflows/ci.yml)

# Афіша подій (Event Board API)

## Призначення

Вебсервіс на FastAPI для публікації, перегляду та керування анонсами заходів — лекцій, воркшопів, культурних і студентських подій. Сервіс надає REST API для створення, перегляду та керування записами про події зі зберіганням даних у пам'яті процесу.

## Вимоги

- Python `3.12` або новіший
- `make` (`GNU Make`)
- Git (та за потреби Docker / GitHub Codespaces)

## Запуск

1. Клонуйте репозиторій: `git clone https://github.com/darynadyachuk/engineering-culture-dyachuk.git && cd engineering-culture-dyachuk`
2. Створіть `.env`: `cp .env.example .env`
3. Запустіть сервіс: `make run`
4. Перевірте `/health`: `curl -i http://127.0.0.1:8000/health` (очікується HTTP `200`).
5. Запуск образу з релізу: `docker run --rm -p 8000:8000 ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.0`

## Конфігурація

Скопіюйте `.env.example` у `.env` і за потреби змініть значення:

| Змінна | Що робить | Значення за замовчуванням |
| --- | --- | --- |
| `APP_NAME` | Назва сервісу в метаданих API | значення з `src/app/config.py` |
| `APP_ENV` | Середовище запуску сервісу | значення з `src/app/config.py` |
| `APP_HOST` | Хост сервера | `127.0.0.1` |
| `APP_PORT` | Порт сервера | `8000` |
| `APP_LOG_LEVEL` | Рівень логування | значення з `src/app/config.py` |
| `APP_RELOAD` | Автоперезапуск при зміні коду | значення з `src/app/config.py` |
| `INTERNAL_API_KEY` | Ключ доступу до `/summary` | порожнє / задається в `.env` |

## Тести

Запустіть `make test` та `make lint` — очікується успішне проходження тестів (код виходу `0`) і перевірок лінтера.

## Документація

- Репозиторій: [docs/](docs/) ([безпека](docs/security.md), [відкат](docs/rollback.md), [CI](docs/ci.md), [ADR](docs/adr/))
- Сайт (GitHub Pages): [https://darynadyachuk.github.io/engineering-culture-dyachuk/](https://darynadyachuk.github.io/engineering-culture-dyachuk/)
