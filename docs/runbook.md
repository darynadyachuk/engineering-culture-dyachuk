# Runbook

## Як запустити

```bash
cp .env.example .env
make run
```

## Як перевірити, що сервіс живий

```bash
curl -i http://127.0.0.1:8000/health
```

Очікувана відповідь: HTTP `200`.

## Де логи

```bash
docker logs <container_id_or_name>
```

## Як відкотити реліз

Див. [порядок відкату](rollback.md):

```bash
docker run --rm -p 8000:8000 ghcr.io/darynadyachuk/engineering-culture-dyachuk:v0.1.0
```
