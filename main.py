import asyncio
import logging
import os

from dotenv import load_dotenv
from telethon import TelegramClient, events

load_dotenv()

API_ID = int(os.environ["TELEGRAM_API_ID"])
API_HASH = os.environ["TELEGRAM_API_HASH"]

# Session dosyası her zaman main.py'nin yanında — çalışma dizininden bağımsız
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_SESSION_NAME = os.environ.get("SESSION_NAME", "originals_session")
SESSION_PATH = os.path.join(_BASE_DIR, _SESSION_NAME)

SOURCE_CHANNEL = os.environ.get("SOURCE_CHANNEL", "Stakelivechallenges")
DEST_CHANNEL = os.environ.get("DEST_CHANNEL", "stakeoriginalch")
KEYWORDS = [kw.strip() for kw in os.environ.get("KEYWORDS", "Originals").split(",")]
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

client = TelegramClient(SESSION_PATH, API_ID, API_HASH)


@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    try:
        text = event.message.text or ""
        if any(kw.lower() in text.lower() for kw in KEYWORDS):
            logger.info("Keyword match — forwarding message id=%s", event.message.id)
            await client.forward_messages(DEST_CHANNEL, event.message)
    except Exception:
        logger.exception("Error while handling message id=%s", event.message.id)


async def main():
    logger.info("Starting Originals Forwarder (session=%s)", SESSION_PATH)
    logger.info("Watching '%s' for keywords: %s", SOURCE_CHANNEL, KEYWORDS)
    await client.start()
    logger.info("Client started. Listening for messages...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
