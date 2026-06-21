# LOG.md

## 2026-06-21

### Решения

- Бот работает через long polling, без веб-сервера.
- Убраны inline-кнопки и настройки мини-приложения.
- Кнопка «Играть» встроена в интерфейс MAX через админку.
- Бот отправляет только текстовое приветствие.
- Добавлен `Dockerfile` и инструкция в `README.md` для развёртывания на Linux.

### Файлы

- `bot.py` — минимальный код: `bot_started` + `/start`.
- `Dockerfile` — образ Python 3.12 slim.
- `.dockerignore` — исключения.
- `.env.example` — только `MAX_BOT_TOKEN`.
- `requirements.txt` — `requests`, `python-dotenv`.
- `README.md` — команды Docker.
- `AGENTS.md`, `LOG.md`.
