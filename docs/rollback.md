# Відкат 0.1.1 на 0.1.0

Відтворено на Docker-ранері GitHub Actions із публічними образами GHCR. [Лог прогону](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/runs/49335732669).

## Що сталось

Запустили версію 0.1.1 без APP_ENV.

```bash
docker run --rm -p 8000:8000 ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.1
```

Останні рядки логу:

```text
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.
ERROR:    Application startup failed. Exiting.
```

## Як зрозуміли

Рядок RuntimeError прямо вказав на відсутню змінну APP_ENV. Від запуску до фіксації причини минуло 0.987 с.

## Що зробили

Запустили попередню версію. У контрольному прогоні контейнер працював у фоновому режимі, поки перевіряли /health.

```bash
docker run --rm -p 8000:8000 ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.0
curl -fsS http://127.0.0.1:8000/health
```

```json
{"status":"ok","version":"0.1.0"}
```

Від першого запуску 0.1.1 до успішної відповіді /health на 0.1.0 минуло 2.13 с (0,035 хв). Обидва образи були завантажені до початку заміру.

## Що далі

Перевірили, що 0.1.1 запускається з явно заданою змінною. У README залишили перевірену команду запуску стабільної 0.1.0.

```bash
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.1
```

## Що зробили б інакше

Додали б до нотаток релізу повну команду запуску з APP_ENV. Перед оновленням запускали б опублікований образ із конфігурацією майбутнього середовища та перевіряли /health.
