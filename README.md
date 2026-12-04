# my-plugin-top-5-for-Claude-on-python-3.12

A collection of Python 3.12 [MCP](https://modelcontextprotocol.io) servers that expose
WhatsApp (Green API), Telegram, NVIDIA AI, VirtualBox, desktop apps, dev tools, media
devices, and a local AI site router as tools for Claude Desktop and other MCP clients.

## Servers

| Server | File | Description |
| --- | --- | --- |
| `green-api-whatsapp` | `servers/whatsapp_mcp_server.py` | Manage the connected WhatsApp number: account info, chats, history, contacts, sending text and files. |
| `telegram-user` | `servers/telegram_mcp_server.py` | Check Telegram credentials and send messages through the Bot API. |
| `nvidia-ai` | `servers/nvidia_mcp_server.py` | Ask NVIDIA-hosted models (OpenAI-compatible API). |
| `virtualbox-pc` | `servers/virtualbox_mcp_server.py` | List, start, stop, snapshot VMs and run guest commands. |
| `desktop-apps` | `servers/desktop_apps_mcp_server.py` | Launch installed Windows desktop applications. |
| `dev-tools` | `servers/dev_tools_mcp_server.py` | Runtime status, run Python/JS/JAR files, npm and Docker helpers. |
| `media-devices` | `servers/media_devices_mcp_server.py` | List cameras/microphones and open Windows sound/privacy settings. |
| `ai-router` | `servers/ai_router_mcp_server.py` | Talk to the local AI site router (`servers/ai_router.py`). |

## Requirements

- Python 3.12+
- Windows (VirtualBox, desktop apps, and media device servers are Windows-specific)
- VirtualBox, Docker, Node.js, and Java only for the servers that use them

Install the Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Configuration

All secrets are read from environment variables. Copy `.env.example` to `.env` and fill in
your values, or set them as user environment variables before starting Claude Desktop.

| Variable | Used by | Purpose |
| --- | --- | --- |
| `GREEN_API_INSTANCE_ID` | WhatsApp | Green API instance ID |
| `GREEN_API_TOKEN` | WhatsApp | Green API token |
| `GREEN_API_BASE_URL` | WhatsApp | Optional API host. Defaults to `https://<first 4 digits of the instance id>.api.greenapi.com` |
| `TELEGRAM_API_ID` | Telegram | Telegram API ID |
| `TELEGRAM_API_HASH` | Telegram | Telegram API hash |
| `TELEGRAM_BOT_TOKEN` | Telegram | Bot token used for sending |
| `NVIDIA_API_KEY` | NVIDIA | NVIDIA API key |
| `NVIDIA_BASE_URL` | NVIDIA | Optional API base URL |
| `VBOXMANAGE_PATH` | VirtualBox | Optional path to `VBoxManage.exe` |
| `VBOX_DEFAULT_VM` | VirtualBox | Optional default VM name |
| `DOCKER_DESKTOP_PATH` | Dev tools | Optional path to Docker Desktop |
| `JAVA_PATH` / `JAVAC_PATH` | Dev tools | Optional JDK paths |

> Never commit `.env` or real credentials. The included `.gitignore` already excludes them.

## Install as a Claude plugin

The repository is also a valid Claude plugin (`.claude-plugin/plugin.json` + `.mcp.json` +
`skills/mcp-toolkit/SKILL.md`). Zip the repository contents so that `.claude-plugin/` is at
the archive root, then in the Claude app open **Plugins → Upload a plugin** and select the
zip.

Local MCP servers load in Cowork tasks and in Claude Code, not in claude.ai chat. After
uploading, open a Cowork task and ask Claude which tools it has. Set the credential
environment variables first, or use a copy of `.mcp.json` with the values filled in.

## Claude Desktop setup

Copy `claude_desktop_config.example.json` into your Claude Desktop configuration and update
the absolute paths. On Windows the file is usually located at:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Example entry:

```json
{
  "mcpServers": {
    "green-api-whatsapp": {
      "command": "python",
      "args": ["C:\\path\\to\\servers\\whatsapp_mcp_server.py"],
      "env": {
        "GREEN_API_INSTANCE_ID": "your-instance-id",
        "GREEN_API_TOKEN": "your-token",
        "GREEN_API_BASE_URL": "https://7107.api.greenapi.com"
      }
    }
  }
}
```

Restart Claude Desktop after changing the configuration.

## Local AI router

`servers/ai_router.py` is a small Flask service that opens AI websites in the default
browser. Start it before using the `ai-router` MCP server:

```powershell
python servers\ai_router.py
```

It listens on `http://127.0.0.1:8765`.

## Security notes

- These servers can control your desktop, VMs, Docker, and messaging accounts. Run them only
  on a machine you trust and review the code before enabling them.
- Credentials are never stored in the repository; keep them in environment variables.
- The `virtualbox-pc` server passes guest credentials on the command line to `VBoxManage`.
  Use it only on a trusted local machine.

## License

MIT
