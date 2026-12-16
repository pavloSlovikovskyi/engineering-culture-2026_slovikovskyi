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

Для поточного коду запустіть сервіс за README. JSON-події йдуть у стандартний потік помилок процесу, а при перенаправленні виводу їх можна читати з service-after.log. Для образу v0.1.0 команда docker logs показує логи релізу.

Перевірка поточного сервісу:

```bash
curl -fsS http://127.0.0.1:8000/metrics
python3 tools/healthcheck.py http://127.0.0.1:8000
```

Метрики повертаються в JSON. Healthcheck завершується з кодом 0 для HTTP 200. [Цілі та джерела метрик](slo.md).

## Як відкотити реліз

```bash
docker stop booking
```

Після зупинки поточної версії перейдіть до [команд запуску попереднього образу й перевірки](rollback.md).
