import os
import time
import logging

import requests
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

API_BASE = "https://platform-api.max.ru"
TOKEN = os.getenv("MAX_BOT_TOKEN", "").strip()


def api_call(method: str, path: str, **kwargs):
    url = f"{API_BASE}{path}"
    headers = kwargs.pop("headers", {})
    headers.setdefault("Authorization", TOKEN)
    if method in ("POST", "PATCH", "PUT"):
        headers.setdefault("Content-Type", "application/json")
    return requests.request(method, url, headers=headers, **kwargs)


def user_name(user: dict) -> str:
    # MAX часто присылает уже полное имя в поле name
    name = user.get("name", "").strip()
    if name:
        return name

    first = user.get("first_name", "").strip()
    last = user.get("last_name", "").strip()
    return f"{first} {last}".strip() or "друг"


def greeting(name: str) -> str:
    return f"Привет, {name}! \n\nНажми кнопку «Играть», чтобы начать!"


def send_message(user_id: int, text: str):
    if not user_id:
        return
    try:
        api_call("POST", "/messages", params={"user_id": user_id}, json={"text": text})
        logging.info("Ответ отправлен пользователю %s", user_id)
    except Exception as exc:
        logging.error("Ошибка отправки: %s", exc)


def handle_update(update: dict):
    update_type = update.get("update_type")

    if update_type == "bot_started":
        user = update.get("user") or {}
        user_id = user.get("user_id") or update.get("chat_id")
        send_message(user_id, greeting(user_name(user)))

    elif update_type == "message_created":
        message = update.get("message") or {}
        body = message.get("body") or {}
        text = body.get("text", "")
        sender = message.get("sender") or {}

        if text and text.strip().lstrip("/").lower() == "start":
            send_message(sender.get("user_id"), greeting(user_name(sender)))


def poll():
    marker = None
    while True:
        try:
            resp = api_call(
                "GET",
                "/updates",
                params={
                    "limit": 100,
                    "timeout": 30,
                    "marker": marker,
                    "types": "bot_started,message_created",
                },
            )
            resp.raise_for_status()
            data = resp.json()

            for update in data.get("updates", []):
                handle_update(update)

            marker = data.get("marker")
        except (requests.Timeout, requests.ConnectionError) as exc:
            logging.debug("Переподключение после таймаута/разрыва: %s", exc)
            time.sleep(5)
        except requests.RequestException as exc:
            logging.error("Ошибка polling: %s", exc)
            time.sleep(5)


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("Укажи MAX_BOT_TOKEN в .env")

    logging.info("Бот запущен")
    try:
        poll()
    except KeyboardInterrupt:
        logging.info("Бот остановлен")
