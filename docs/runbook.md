# Runbook

## Як запустити

```bash
cp .env.example .env
make run
```

## Як перевірити, що сервіс живий

```bash
curl -i http://127.0.0.1:8000/health(http://127.0.0.1:8000/health)
```

Очікувана відповідь: HTTP `200`.

## Як подивитись стан сервісу

```bash
curl -s http://127.0.0.1:8000/metrics(http://127.0.0.1:8000/metrics)
```

Лічильники зберігаються в пам'яті процесу і після перезапуску сервісу обнуляються.

## Де логи

Логи пишуться у `stdout` (під час запуску в Codespace/локально зберігаються у файл, наприклад `service2.log`):

```bash
APP_ENV=local make run > service2.log 2>&1
```

(У контейнері за потреби: `docker logs <container_id_or_name>`.)

## Як відкотити реліз

Див. [порядок відкату](rollback.md):

```bash
docker run --rm -p 8000:8000 ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.0
```
## Інцидент: 500 на GET /items (ZeroDivisionError у archive.py)

Як побачити проблему:
- grep -m1 '"status": 500' incident.log
- grep -c '"status": 500' incident.log

Що зробити першим:
1. python3 tools/healthcheck.py [http://127.0.0.1:8000](http://127.0.0.1:8000)
2. Прибрати виклик window.observe(len(items)) у src/app/storage.py через окремий PR і перезапустити сервіс.
3. Перевірити tools/load.py --seconds 120 — у звіті не має бути статусів 500.
