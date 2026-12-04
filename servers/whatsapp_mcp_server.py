import os

import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("green-api-whatsapp")

instance_id = os.getenv("GREEN_API_INSTANCE_ID", "")
api_token = os.getenv("GREEN_API_TOKEN", "")
base_url = os.getenv("GREEN_API_BASE_URL", "")

TIMEOUT = 30


def _base_url() -> str:
    if base_url:
        return base_url.rstrip("/")
    # Green API host is the first four digits of the instance ID, e.g.
    # instance 7107591474 -> https://7107.api.greenapi.com
    if instance_id:
        return f"https://{instance_id[:4]}.api.greenapi.com"
    return ""


def _instance_url() -> str:
    return f"{_base_url()}/waInstance{instance_id}"


def _missing_credentials() -> bool:
    return not instance_id or not api_token or not _base_url()


def _error(message: str) -> dict:
    return {"error": message}


def _get(method: str, params: dict | None = None) -> dict | list:
    if _missing_credentials():
        return _error("Green API credentials are missing")
    try:
        response = requests.get(
            f"{_instance_url()}/{method}/{api_token}",
            params=params,
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as error:
        return _error(f"Green API HTTP {error.response.status_code}: {error.response.text[:500]}")
    except requests.RequestException as error:
        return _error(f"Green API request failed: {type(error).__name__}")


def _post(method: str, payload: dict) -> dict | list:
    if _missing_credentials():
        return _error("Green API credentials are missing")
    try:
        response = requests.post(
            f"{_instance_url()}/{method}/{api_token}",
            json=payload,
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as error:
        return _error(f"Green API HTTP {error.response.status_code}: {error.response.text[:500]}")
    except requests.RequestException as error:
        return _error(f"Green API request failed: {type(error).__name__}")


def _chat_id(value: str) -> str:
    """Accept 79001234567, 79001234567@c.us, or 123456789012345@lid."""
    value = value.strip()
    if "@" in value:
        return value
    digits = "".join(character for character in value if character.isdigit())
    return f"{digits}@c.us"


def _phone_digits(value: str) -> str:
    return "".join(character for character in value if character.isdigit())


@mcp.tool()
def whatsapp_status() -> dict:
    """Check Green API instance authorization status."""
    return _get("getStateInstance")


@mcp.tool()
def whatsapp_account_info() -> dict:
    """Show the connected WhatsApp account: phone number, state, device, and avatar."""
    info = _get("getWaSettings")
    if isinstance(info, dict) and "error" in info:
        return info
    keys = (
        "stateInstance",
        "phone",
        "chatId",
        "deviceId",
        "historySyncProgress",
        "suspendedUntil",
        "avatar",
    )
    return {key: info.get(key) for key in keys if key in info}


@mcp.tool()
def send_whatsapp_message(phone: str, message: str) -> dict:
    """Send a WhatsApp text message. Phone must contain country code, digits only."""
    return _post(
        "sendMessage",
        {"chatId": _chat_id(phone), "message": message},
    )


@mcp.tool()
def whatsapp_send_to_self(message: str) -> dict:
    """Send a WhatsApp message from the connected number to itself (Saved messages chat)."""
    info = _get("getWaSettings")
    if isinstance(info, dict) and "error" in info:
        return info
    phone = str(info.get("phone", "")).strip()
    if not phone:
        return _error("The instance is not authorized, so its phone number is unknown")
    return send_whatsapp_message(phone, message)


@mcp.tool()
def send_whatsapp_file(phone: str, url_file: str, file_name: str, caption: str = "") -> dict:
    """Send an image, video, audio, or document by public URL."""
    payload = {
        "chatId": _chat_id(phone),
        "urlFile": url_file,
        "fileName": file_name,
    }
    if caption:
        payload["caption"] = caption
    return _post("sendFileByUrl", payload)


@mcp.tool()
def whatsapp_list_chats(count: int = 20) -> dict | list:
    """List recent chats of the connected account, newest first."""
    count = max(1, min(int(count), 100))
    return _get("getChats", {"count": count})


@mcp.tool()
def whatsapp_chat_history(chat: str, count: int = 20) -> dict | list:
    """Read the last messages of a chat. Chat can be a phone number, @c.us, @g.us, or @lid."""
    count = max(1, min(int(count), 100))
    return _post("getChatHistory", {"chatId": _chat_id(chat), "count": count})


@mcp.tool()
def whatsapp_list_contacts(count: int = 50, groups_only: bool = False) -> dict | list:
    """List contacts or groups known to the connected account."""
    params: dict = {"count": max(1, min(int(count), 1000))}
    if groups_only:
        params["group"] = "true"
    return _get("getContacts", params)


@mcp.tool()
def whatsapp_contact_info(phone: str) -> dict | list:
    """Show WhatsApp profile information for a phone number or chat id."""
    return _post("getContactInfo", {"chatId": _chat_id(phone)})


@mcp.tool()
def whatsapp_check_number(phone: str) -> dict | list:
    """Check whether a phone number is registered on WhatsApp."""
    return _post("checkWhatsapp", {"phoneNumber": _phone_digits(phone)})


@mcp.tool()
def whatsapp_last_incoming(minutes: int = 60) -> dict | list:
    """Show incoming messages received during the last N minutes."""
    minutes = max(1, min(int(minutes), 10080))
    return _get("lastIncomingMessages", {"minutes": minutes})


@mcp.tool()
def whatsapp_last_outgoing(minutes: int = 60) -> dict | list:
    """Show outgoing messages sent during the last N minutes."""
    minutes = max(1, min(int(minutes), 10080))
    return _get("lastOutgoingMessages", {"minutes": minutes})


@mcp.tool()
def whatsapp_mark_chat_read(chat: str) -> dict | list:
    """Mark a chat as read."""
    return _post("readChat", {"chatId": _chat_id(chat)})


if __name__ == "__main__":
    mcp.run()
