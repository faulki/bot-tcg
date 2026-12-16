"""Envoi des notifications sur Telegram (via un bot Telegram à toi, voir README).

Le jeton du bot et l'identifiant de ta conversation viennent des variables
d'environnement TELEGRAM_TOKEN / TELEGRAM_CHAT_ID (secrets GitHub), sinon de config_local.py.
"""
import html
import json
import os
import urllib.request

import config

TOKEN = os.environ.get("TELEGRAM_TOKEN") or config.TELEGRAM_TOKEN
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID") or config.TELEGRAM_CHAT_ID
MAX_LEN = 4000  # Telegram refuse les messages de plus de 4096 caractères


def api(method, payload=None):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(payload or {}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)["result"]


def send(title, message, silent=False, url=None, button="Ouvrir Bandai TCG+"):
    """Envoie « titre en gras + message ». silent=True : arrive sans son.
    Ne fait rien si Telegram n'est pas configuré. Lève une exception en cas d'échec."""
    if not (TOKEN and CHAT_ID):
        return
    text = f"<b>{html.escape(title)}</b>\n\n{html.escape(message)}"
    if len(text) > MAX_LEN:
        text = text[:MAX_LEN] + "…"
    payload = {"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML",
               "disable_web_page_preview": True, "disable_notification": silent}
    if url:
        payload["reply_markup"] = {"inline_keyboard": [[{"text": button, "url": url}]]}
    api("sendMessage", payload)


def find_chat_ids():
    """Conversations qui ont récemment écrit au bot (pour trouver TELEGRAM_CHAT_ID)."""
    chats = {}
    for update in api("getUpdates"):
        msg = update.get("message") or update.get("my_chat_member") or {}
        chat = msg.get("chat")
        if chat:
            chats[chat["id"]] = chat.get("first_name") or chat.get("title") or ""
    return chats


if __name__ == "__main__":
    # python telegram_notif.py : affiche l'identifiant de ta conversation avec le bot
    if not TOKEN:
        print("Mets d'abord TELEGRAM_TOKEN dans config_local.py.")
    else:
        found = find_chat_ids()
        if not found:
            print("Aucun message reçu : envoie « /start » à ton bot sur Telegram, puis relance.")
        for chat_id, name in found.items():
            print(f"TELEGRAM_CHAT_ID = \"{chat_id}\"   ({name})")
