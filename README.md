[![CI](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml)

# Бронювання аудиторій

## Призначення

Сервіс допомагає організатору занять вести список заявок на бронювання аудиторій. Через HTTP API можна створювати, переглядати, оновлювати й видаляти заявки. Список можна фільтрувати за статусом і сортувати за датою. Дані зберігаються в пам’яті до перезапуску.

## Вимоги

Для запуску з коду потрібні Git, Bash, GNU Make, Python 3.12 або новіший і модуль venv. На Windows використовуйте WSL або GitHub Codespaces. Для запуску готового образу потрібен запущений Docker Engine, наприклад Docker Desktop із Linux-контейнерами.

## Запуск

```bash
git clone https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi.git
cd engineering-culture-2026_slovikovskyi
cp .env.example .env
APP_ENV=local make run
```

У Codespaces репозиторій уже клоновано. Виконайте дві останні команди в його терміналі.

У другому терміналі виконайте `curl -fsS http://127.0.0.1:8000/health`. Поточний код повертає HTTP 200 і `{"status":"ok","version":"0.1.1"}`. Інтерактивна документація доступна на `/docs`.

### Запуск з релізу

```bash
docker run --rm -p 8000:8000 ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.0
```

Для цього образу `/health` повертає `{"status":"ok","version":"0.1.0"}`.

## Конфігурація

Локальні значення можна задати в `.env`. Для запуску з поточного коду встановіть `APP_ENV=local`. У контейнері передавайте потрібні змінні через середовище.

| Змінна | Призначення | Типове значення |
| --- | --- | --- |
| `APP_NAME` | Назва сервісу | `Starter Service` |
| `APP_ENV` | Назва середовища | Обов’язкова |
| `APP_HOST` | Адреса прослуховування | `127.0.0.1`, в образі `0.0.0.0` |
| `APP_PORT` | Порт сервісу | `8000` |
| `APP_LOG_LEVEL` | Рівень логування | `info` |
| `APP_RELOAD` | Автоматичне перезавантаження | `0`, команда `make run` задає `1` |
| `INTERNAL_API_KEY` | Ключ до `/summary` | Порожнє значення вимикає зведення з HTTP 503 |

## Тести

```bash
make test
make lint
```

Очікується код виходу 0. Перша команда запускає pytest, друга перевіряє форматування й правила Ruff.

## Документація

- [Файли документації](docs/)
- [Сайт GitHub Pages](https://pavloslovikovskyi.github.io/engineering-culture-2026_slovikovskyi/)
