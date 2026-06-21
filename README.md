# MAX Simple Bot

Минимальный бот для мессенджера MAX.

## Что делает

- Приветствует пользователя по имени при открытии бота (событие `bot_started`).
- Приветствует на сообщение `/start` или `start`.
- Предлагает нажать кнопку «Играть», которая уже встроена в интерфейс MAX через админку.

## Запуск через Docker на Linux-сервере

### 1. Подготовь `.env`

Создай файл `.env` в корне проекта:

```bash
cp .env.example .env
nano .env
```

Заполни:

```env
MAX_BOT_TOKEN=your_bot_token_here
```

### 2. Установи Docker

Если Docker ещё не установлен:

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
# Перезайди в систему или выполни:
newgrp docker
```

### 3. Собери образ

```bash
docker build -t max-bot .
```

### 4. Запусти контейнер

```bash
docker run -d --name max-bot --env-file .env --restart unless-stopped max-bot
```

### 5. Смотри логи

```bash
docker logs -f max-bot
```

Чтобы выйти из просмотра логов, нажми `Ctrl+C`.

### 6. Остановка и удаление

```bash
# Остановить
docker stop max-bot

# Удалить контейнер
docker rm max-bot

# Перезапустить
docker restart max-bot

# Пересобрать и перезапустить
 docker stop max-bot && docker rm max-bot
docker build -t max-bot .
docker run -d --name max-bot --env-file .env --restart unless-stopped max-bot
```

## Обновление бота

Если ты изменил `bot.py` и хочешь обновить контейнер:

```bash
docker stop max-bot
docker rm max-bot
docker build -t max-bot .
docker run -d --name max-bot --env-file .env --restart unless-stopped max-bot
```

Или короткой командой:

```bash
docker build -t max-bot . && docker stop max-bot && docker rm max-bot && docker run -d --name max-bot --env-file .env --restart unless-stopped max-bot
```

## Разработка без Docker

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bot.py
```
