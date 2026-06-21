# AGENTS.md

## Приложение

Минимальный бот для мессенджера MAX.

## Функционал

1. Приветствует пользователя по имени при открытии бота (событие `bot_started`).
2. Приветствует на сообщение `/start` или `start`.
3. Предлагает нажать кнопку «Играть», которая встроена в интерфейс MAX через админку.

## Стек

- Python 3.12
- requests
- python-dotenv
- Long polling без веб-сервера
- Docker для развёртывания на Linux

## Файлы

- `bot.py` — единственный рабочий файл
- `Dockerfile` — сборка Docker-образа
- `.dockerignore` — исключения из образа
- `.env.example` — шаблон переменных
- `requirements.txt` — зависимости
- `README.md` — инструкция по запуску
- `AGENTS.md`, `LOG.md`

## Переменные окружения

| Переменная | Описание |
|---|---|
| `MAX_BOT_TOKEN` | Токен бота из админки MAX |

## Docker

Сборка:
```bash
docker build -t max-bot .
```

Запуск:
```bash
docker run -d --name max-bot --env-file .env --restart unless-stopped max-bot
```

## API

- `GET /updates` — получение событий через long polling.
- `POST /messages` — отправка текстовых сообщений.
