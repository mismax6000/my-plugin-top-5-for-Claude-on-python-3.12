---
name: mcp-toolkit
description: Use the local MCP tools bundled in this plugin. Use when the user asks to send a WhatsApp or Telegram message, ask an NVIDIA-hosted AI model, manage VirtualBox virtual machines, launch a Windows desktop app, run Python/JavaScript/Java or Docker commands, check cameras and microphones, or open an AI website through the local router.
---

# MCP Toolkit 5

This plugin bundles eight local MCP servers. They run on the user's computer, so they work in Cowork tasks and in Claude Code, not in claude.ai chat.

## Before using a server

The servers need Python 3.12 with the packages from `requirements.txt`. If a server fails to start, ask the user to run:

```powershell
python -m pip install -r requirements.txt
```

The WhatsApp, Telegram, and NVIDIA servers also need credentials in environment variables. If a tool reports that credentials are missing, tell the user which variable is missing and stop; do not invent or guess credentials.

## WhatsApp (server `green-api-whatsapp`)

- `whatsapp_status` — check that the Green API instance is authorized.
- `whatsapp_account_info` — show the connected WhatsApp number, state, device, and avatar. Use this when the user asks "what is my WhatsApp number" or "am I connected".
- `send_whatsapp_message(phone, message)` — send a text message from the connected number. `phone` must be digits only with the country code.
- `whatsapp_send_to_self(message)` — send a message from the connected number to its own "Saved messages" chat.
- `send_whatsapp_file(phone, url_file, file_name, caption)` — send an image, video, audio, or document by public URL.
- `whatsapp_list_chats(count)` — list recent chats, newest first.
- `whatsapp_chat_history(chat, count)` — read the last messages of a chat. `chat` accepts a phone number, `@c.us`, `@g.us`, or `@lid`.
- `whatsapp_list_contacts(count, groups_only)` — list contacts or groups.
- `whatsapp_contact_info(phone)` — show the WhatsApp profile for a number.
- `whatsapp_check_number(phone)` — check whether a number is registered on WhatsApp.
- `whatsapp_last_incoming(minutes)` — show incoming messages from the last N minutes.
- `whatsapp_last_outgoing(minutes)` — show outgoing messages from the last N minutes.
- `whatsapp_mark_chat_read(chat)` — mark a chat as read.

The connected number is the WhatsApp account linked to the Green API instance. All sends come from that number. Confirm with the user before sending a message to a real person.

## Telegram (server `telegram-user`)

- `telegram_status` — report which Telegram credentials are configured.
- `send_telegram_message(chat_id, text)` — send a message through the Bot API.

## NVIDIA AI (server `nvidia-ai`)

- `nvidia_status` — check that `NVIDIA_API_KEY` is configured.
- `ask_nvidia(prompt, model)` — send a prompt to an NVIDIA-hosted model. The default model is `meta/llama-3.3-70b-instruct`.

## VirtualBox (server `virtualbox-pc`)

- `list_virtual_machines` — list registered VMs.
- `virtual_machine_status(vm_name)` — show a VM's state.
- `start_virtual_machine(vm_name, headless)` — start a VM.
- `stop_virtual_machine(vm_name, force)` — stop a VM gracefully or power it off.
- `run_in_virtual_machine(command, vm_name, username, password)` — run a command through Guest Control. Requires Guest Additions and guest credentials.
- `create_virtual_machine_snapshot(vm_name, snapshot_name)` — snapshot a VM before a risky change.

## Desktop apps (server `desktop-apps`)

Tools launch installed Windows applications such as Chrome, Edge, VS Code, Discord, Telegram, WhatsApp, Spotify, OBS, Android Studio, BlueStacks, and others. Call the tool that matches the app the user names; if the tool returns `started: false`, report the path from the error instead of trying random alternatives.

## Dev tools (server `dev-tools`)

- `node_status`, `language_status` — check runtimes.
- `run_python_file`, `run_javascript_file`, `run_java_jar` — run a file and return stdout/stderr.
- `npm_run(project_directory, script)` — run an npm script.
- `docker_status`, `launch_docker_desktop`, `docker_compose`, `docker_build` — Docker helpers.

Always show the user the `returncode`, `stdout`, and `stderr` when a command fails.

## Media devices (server `media-devices`)

- `media_device_status` — list cameras and microphones.
- `open_microphone_privacy_settings`, `open_camera_privacy_settings`, `open_sound_settings` — open the matching Windows settings page.
- `open_camera_app` — open the Windows Camera app.

## AI site router (server `ai-router`)

- `ai_router_health` — check that the local router is running.
- `ai_router_sites` — list available sites.
- `open_ai_site(site)` — open a site in the default browser. The router service (`servers/ai_router.py`) must be running on `http://127.0.0.1:8765`; start it with `python servers/ai_router.py` if health fails.

## Safety

These tools can control the desktop, VMs, Docker, and messaging accounts. Confirm with the user before destructive actions such as powering off a VM, deleting containers, or sending messages to people.
