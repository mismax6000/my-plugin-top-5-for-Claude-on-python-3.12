import os
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("telegram-user")
api_id = os.getenv("TELEGRAM_API_ID", "")
api_hash = os.getenv("TELEGRAM_API_HASH", "")
bot_token = os.getenv("TELEGRAM_BOT_TOKEN", "")

@mcp.tool()
def telegram_status() -> dict:
    """Report Telegram credentials and whether Bot API mode is available."""
    return {
        "api_id_configured": bool(api_id),
        "api_hash_configured": bool(api_hash),
        "bot_token_configured": bool(bot_token),
        "mode": "Bot API" if bot_token else "Client API credentials only",
    }

@mcp.tool()
def send_telegram_message(chat_id: str, text: str) -> dict:
    """Send a Telegram message using a bot token."""
    if not bot_token:
        return {"error": "TELEGRAM_BOT_TOKEN is missing"}
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    response = requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=30)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    mcp.run()
