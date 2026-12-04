import os
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("green-api-whatsapp")
instance_id = os.getenv("GREEN_API_INSTANCE_ID", "")
api_token = os.getenv("GREEN_API_TOKEN", "")
base_url = os.getenv("GREEN_API_BASE_URL", "")

@mcp.tool()
def whatsapp_status() -> dict:
    """Check Green API instance authorization status."""
    if not instance_id or not api_token or not base_url:
        return {"error": "Green API credentials are missing"}
    url = f"{base_url}/waInstance{instance_id}/getStateInstance/{api_token}"
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()

@mcp.tool()
def send_whatsapp_message(phone: str, message: str) -> dict:
    """Send a WhatsApp text message. Phone must contain country code, digits only."""
    if not instance_id or not api_token or not base_url:
        return {"error": "Green API credentials are missing"}
    chat_id = "".join(ch for ch in phone if ch.isdigit()) + "@c.us"
    url = f"{base_url}/waInstance{instance_id}/sendMessage/{api_token}"
    response = requests.post(url, json={"chatId": chat_id, "message": message}, timeout=30)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    mcp.run()
