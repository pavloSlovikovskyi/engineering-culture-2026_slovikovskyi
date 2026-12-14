[![CI](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml)

# Бронювання аудиторій

Цей сервіс допомагає організатору занять вести перелік заявок на аудиторії. Організатор може створити заявку з назвою, описом і статусом через `POST /items`. Усі заявки доступні через `GET /items`, а окрему можна переглянути за її номером через `GET /items/{item_id}`. Список зберігається в пам’яті до перезапуску сервісу.

## Запуск

У GitHub Codespaces відкрийте термінал репозиторію та виконайте `make run`. Для локального запуску в Linux потрібні Git, Python 3.12 або новіший, модуль venv і make.

```bash
git clone https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi.git
cd engineering-culture-2026_slovikovskyi
make run
```

Залиште сервіс запущеним. У другому терміналі перевірте його доступність:

```bash
curl -i http://127.0.0.1:8000/health
```

Відповідь має містити код 200. Щоб створити першу заявку, відкрийте `/docs` на тій самій адресі, виберіть `POST /items` і введіть вигадану назву, наприклад «Майстерня в залі Хмаринка».

## Тести і лінтер

У корені репозиторію виконайте:

```bash
make test
make lint
```

## Змінні оточення

Для власних налаштувань скопіюйте `.env.example` у `.env` та заповніть потрібні поля. Порожні поля використовують типові значення.

| Ключ | Призначення | Типове значення |
| --- | --- | --- |
| APP_NAME | Назва сервісу | Starter Service |
| APP_ENV | Назва середовища | local |
| APP_HOST | Адреса, на якій сервіс слухає запити | 127.0.0.1 |
| APP_PORT | Порт сервісу | 8000 |
| APP_LOG_LEVEL | Рівень деталізації журналу | info |
| APP_RELOAD | Автоматичний перезапуск після зміни коду | 0, команда make run задає 1 |

## Запуск з релізу

```bash
docker run --rm -p 8000:8000 ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.0
```
