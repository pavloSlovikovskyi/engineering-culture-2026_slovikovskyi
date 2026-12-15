# Runbook

## Як запустити

```bash
docker run -d --name booking -p 8000:8000 ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.0
```

Очікується ідентифікатор контейнера.

## Як перевірити, що сервіс живий

```bash
curl -fsS http://127.0.0.1:8000/health
```

Очікується `{"status":"ok","version":"0.1.0"}`.

## Де логи

```bash
docker logs --tail 50 booking
```

Шукайте повідомлення про завершення старту та запити до /health.

## Як відкотити реліз

```bash
docker stop booking
```

Після зупинки поточної версії перейдіть до [команд запуску попереднього образу й перевірки](rollback.md).
