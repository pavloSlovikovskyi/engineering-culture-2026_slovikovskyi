[![CI](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/workflows/ci.yml)

# Бронювання аудиторій

## Призначення

Сервіс допомагає організатору занять вести список заявок на бронювання аудиторій. Через HTTP API можна створювати, переглядати, оновлювати й видаляти заявки. Список можна фільтрувати за статусом, шукати за частиною назви без урахування регістру та сортувати за датою. Приклад запиту: `GET /items?q=майстерня&status=done`. Дані зберігаються в пам’яті до перезапуску.

## Вимоги

Для запуску з коду потрібні Git, Python 3.12 або новіший і модуль `venv`. У Windows можна використовувати PowerShell і Python Launcher (`py --version`). Для команд `make` потрібні Bash і GNU Make, наприклад у WSL або GitHub Codespaces. Для запуску готового образу потрібен запущений Docker Engine, наприклад Docker Desktop із Linux-контейнерами.

## Запуск

### Linux, macOS або WSL (Bash)

```bash
git clone https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi.git
cd engineering-culture-2026_slovikovskyi
cp .env.example .env
APP_ENV=local make run
```

У Codespaces репозиторій уже клоновано. У його терміналі виконайте `cp .env.example .env` і `APP_ENV=local make run`. Щоб відкрити сервіс у браузері, на вкладці **Ports** відкрийте переадресовану адресу порту 8000 і додайте до неї `/health`.

### Windows PowerShell

```powershell
git clone https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi.git
Set-Location engineering-culture-2026_slovikovskyi
Copy-Item .env.example .env
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[dev]'
$env:APP_ENV = 'local'
.\.venv\Scripts\python.exe -m app
```

Поки сервіс працює, у другому терміналі виконайте `curl -fsS http://127.0.0.1:8000/health` у Bash або `curl.exe -fsS http://127.0.0.1:8000/health` у PowerShell. Поточний код повертає HTTP 200 і `{"status":"ok","version":"0.1.1"}`. Інтерактивна документація доступна на `/docs`.

### Запуск з релізу

```bash
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/pavloslovikovskyi/engineering-culture-2026_slovikovskyi:v0.1.1
```

Для опублікованого `v0.1.1` перевірте `/health` тією самою командою. Очікується HTTP 200 і `{"status":"ok","version":"0.1.1"}`. Позначка версії може збігатися з `main`. Образ містить код на момент релізу.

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

У Windows PowerShell після встановлення залежностей виконайте з кореня репозиторію:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m ruff check .
```

Очікується код виходу 0. На момент перевірки pytest показав `51 passed`, а обидві перевірки Ruff завершилися успішно.

## Документація

- [Файли документації](docs/)
- [Сайт GitHub Pages](https://pavloslovikovskyi.github.io/engineering-culture-2026_slovikovskyi/)
