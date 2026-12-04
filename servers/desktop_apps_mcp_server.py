import subprocess
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("desktop-apps")
OBS = r"C:\Program Files\obs-studio\bin\64bit\obs64.exe"
ANDROID_STUDIO = r"C:\Program Files\Android\Android Studio\bin\studio64.exe"
EMULATOR = r"C:\Users\User\AppData\Local\Android\Sdk\emulator\emulator.exe"
VROID_STUDIO = r"C:\Users\User\AppData\Local\Programs\VRoidStudio\2.11.0\VRoidStudio.exe"
DISCORD_UPDATE = r"C:\Users\User\AppData\Local\Discord\Update.exe"
BLENDER = r"C:\Users\User\Downloads\blender-5.4.0-alpha+main.445db6c5f639-windows.amd64-release\blender-5.4.0-alpha+main.445db6c5f639-windows.amd64-release\blender.exe"
CAPCUT = r"C:\Users\User\AppData\Local\CapCut\Apps\CapCut.exe"
BLUESTACKS = r"C:\Program Files\BlueStacks_nxt\HD-Player.exe"
ANTIGRAVITY = r"C:\Users\User\AppData\Local\Programs\Antigravity IDE\Antigravity IDE.exe"
ANYDESK_CANDIDATES = [
    r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe",
    r"C:\Program Files\AnyDesk\AnyDesk.exe",
    r"C:\Users\User\AppData\Local\Programs\AnyDesk\AnyDesk.exe",
]
ANYDESK = next((path for path in ANYDESK_CANDIDATES if Path(path).exists()), ANYDESK_CANDIDATES[0])
TELEGRAM_CANDIDATES = [
    r"C:\Users\User\AppData\Local\Programs\Telegram Desktop\Telegram.exe",
    r"C:\Program Files\Telegram Desktop\Telegram.exe",
]
TELEGRAM = next((path for path in TELEGRAM_CANDIDATES if Path(path).exists()), TELEGRAM_CANDIDATES[0])
WHATSAPP_CANDIDATES = [
    r"C:\Users\User\AppData\Local\WhatsApp\WhatsApp.exe",
    r"C:\Program Files\WhatsApp\WhatsApp.exe",
]
WHATSAPP = next((path for path in WHATSAPP_CANDIDATES if Path(path).exists()), WHATSAPP_CANDIDATES[0])
OUTLOOK_CANDIDATES = [
    r"C:\Program Files\Microsoft Office\root\Office16\OUTLOOK.EXE",
    r"C:\Program Files (x86)\Microsoft Office\root\Office16\OUTLOOK.EXE",
    r"C:\Users\User\AppData\Local\Microsoft\WindowsApps\OUTLOOK.EXE",
    r"C:\Windows\System32\Mail.exe",
]
OUTLOOK = next((path for path in OUTLOOK_CANDIDATES if Path(path).exists()), OUTLOOK_CANDIDATES[0])
GOOGLE_DRIVE_CANDIDATES = [
    r"C:\Program Files\Google\Drive\GoogleDriveFS.exe",
    r"C:\Program Files (x86)\Google\Drive\GoogleDriveFS.exe",
    r"C:\Users\User\AppData\Local\Google\Drive\GoogleDriveFS.exe",
    r"C:\Program Files\Google\Drive\Drive.exe",
    r"C:\Program Files (x86)\Google\Drive\Drive.exe",
    r"C:\Users\User\AppData\Local\Google\Drive\Drive.exe",
]
GOOGLE_DRIVE = next((path for path in GOOGLE_DRIVE_CANDIDATES if Path(path).exists()), "")
ONEDRIVE_CANDIDATES = [
    r"C:\Users\User\AppData\Local\Microsoft\OneDrive\OneDrive.exe",
    r"C:\Program Files\Microsoft OneDrive\OneDrive.exe",
    r"C:\Program Files (x86)\Microsoft OneDrive\OneDrive.exe",
]
ONEDRIVE = next((path for path in ONEDRIVE_CANDIDATES if Path(path).exists()), ONEDRIVE_CANDIDATES[0])
VSCODE = r"C:\Users\User\AppData\Local\Programs\Microsoft VS Code\Code.exe"
EDGE_CANDIDATES = [
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Users\User\AppData\Local\Microsoft\Edge\Application\msedge.exe",
]
EDGE = next((path for path in EDGE_CANDIDATES if Path(path).exists()), EDGE_CANDIDATES[0])
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Users\User\AppData\Local\Google\Chrome\Application\chrome.exe",
]
CHROME = next((path for path in CHROME_CANDIDATES if Path(path).exists()), CHROME_CANDIDATES[0])
CURSOR = r"C:\Users\User\AppData\Local\Programs\cursor\Cursor.exe"
OLKIL = r"C:\Users\User\AppData\Local\Programs\OLKIL\OLKIL.exe"
VLC_CANDIDATES = [
    r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",
    r"C:\Users\User\AppData\Local\Programs\VideoLAN\VLC\vlc.exe",
]
VLC = next((path for path in VLC_CANDIDATES if Path(path).exists()), VLC_CANDIDATES[0])
DICTAPHONE_CANDIDATES = [
    r"C:\Windows\System32\SoundRecorder.exe",
    r"C:\Windows\System32\sndrec32.exe",
]
DICTAPHONE = next((path for path in DICTAPHONE_CANDIDATES if Path(path).exists()), "")
PAINT = r"C:\Windows\System32\mspaint.exe"
MINECRAFT = r"C:\Users\User\AppData\Roaming\.minecraft\minecraft launcher\Minecraft Launcher.exe"
ROBLOX_PLAYER = r"C:\Users\User\AppData\Local\Roblox\Versions\version-d34359a5577645e2\RobloxPlayerBeta.exe"
ROBLOX_STUDIO = r"C:\Users\User\AppData\Local\Roblox\Versions\version-792f462b8fd74d40\RobloxStudioBeta.exe"
EXCEL = r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
POWERPOINT = r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"
WORD = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"


def launch(path: str, arguments: list[str] | None = None) -> dict:
    if not Path(path).exists():
        return {"started": False, "error": f"Executable not found: {path}"}
    try:
        process = subprocess.Popen([path, *(arguments or [])], cwd=str(Path(path).parent), close_fds=True)
        return {"started": True, "pid": process.pid, "path": path}
    except Exception as error:
        return {"started": False, "error": str(error)}


@mcp.tool()
def launch_obs(start_recording: bool = False) -> dict:
    """Launch OBS Studio. Recording can optionally start immediately."""
    arguments = ["--startrecording"] if start_recording else []
    return launch(OBS, arguments)


@mcp.tool()
def launch_android_studio(project_path: str = "") -> dict:
    """Launch Android Studio, optionally opening a project directory."""
    return launch(ANDROID_STUDIO, [project_path] if project_path else [])


@mcp.tool()
def launch_antigravity(project_path: str = "") -> dict:
    """Launch Antigravity IDE, optionally opening a project directory."""
    return launch(ANTIGRAVITY, [project_path] if project_path else [])


@mcp.tool()
def launch_vscode(project_path: str = "") -> dict:
    """Launch Visual Studio Code, optionally opening a project directory."""
    return launch(VSCODE, [project_path] if project_path else [])


@mcp.tool()
def launch_cursor(project_path: str = "") -> dict:
    """Launch Cursor, optionally opening a project directory."""
    return launch(CURSOR, [project_path] if project_path else [])


@mcp.tool()
def launch_olkil(project_path: str = "") -> dict:
    """Launch OLKIL, optionally opening a project directory."""
    return launch(OLKIL, [project_path] if project_path else [])


@mcp.tool()
def launch_vroid_studio() -> dict:
    """Launch VRoid Studio 2.11.0."""
    return launch(VROID_STUDIO)


@mcp.tool()
def launch_minecraft() -> dict:
    """Launch the Minecraft Launcher."""
    return launch(MINECRAFT)


@mcp.tool()
def launch_roblox(studio: bool = False) -> dict:
    """Launch Roblox Player, or Roblox Studio when studio=True."""
    return launch(ROBLOX_STUDIO if studio else ROBLOX_PLAYER)


@mcp.tool()
def launch_excel(file_path: str = "") -> dict:
    """Launch Microsoft Excel, optionally opening a workbook path."""
    if file_path and not Path(file_path).is_file():
        return {"started": False, "error": f"File not found: {file_path}"}
    return launch(EXCEL, [file_path] if file_path else [])


@mcp.tool()
def launch_powerpoint(file_path: str = "") -> dict:
    """Launch Microsoft PowerPoint, optionally opening a presentation path."""
    if file_path and not Path(file_path).is_file():
        return {"started": False, "error": f"File not found: {file_path}"}
    return launch(POWERPOINT, [file_path] if file_path else [])


@mcp.tool()
def launch_word(file_path: str = "") -> dict:
    """Launch Microsoft Word, optionally opening a document path."""
    if file_path and not Path(file_path).is_file():
        return {"started": False, "error": f"File not found: {file_path}"}
    return launch(WORD, [file_path] if file_path else [])


@mcp.tool()
def launch_document(file_path: str = "") -> dict:
    """Open a Word document / document editor."""
    return launch_word(file_path)


@mcp.tool()
def launch_table(file_path: str = "") -> dict:
    """Open an Excel table / spreadsheet."""
    return launch_excel(file_path)


@mcp.tool()
def launch_presentation(file_path: str = "") -> dict:
    """Open a PowerPoint presentation."""
    return launch_powerpoint(file_path)


@mcp.tool()
def launch_vlc(media_file: str = "") -> dict:
    """Launch VLC Media Player, optionally opening a local media file."""
    if media_file and not Path(media_file).is_file():
        return {"started": False, "error": f"File not found: {media_file}"}
    return launch(VLC, [media_file] if media_file else [])


@mcp.tool()
def launch_anydesk() -> dict:
    """Launch AnyDesk for remote desktop access."""
    return launch(ANYDESK)


@mcp.tool()
def launch_telegram() -> dict:
    """Launch Telegram Desktop, or open the web version if the desktop app is unavailable."""
    if Path(TELEGRAM).exists():
        return launch(TELEGRAM)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://web.telegram.org/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://web.telegram.org/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_whatsapp() -> dict:
    """Launch WhatsApp Desktop, or open the web client if the desktop app is unavailable."""
    if Path(WHATSAPP).exists():
        return launch(WHATSAPP)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://web.whatsapp.com/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://web.whatsapp.com/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_edge(url: str = "") -> dict:
    """Launch Microsoft Edge, optionally opening a page URL or a local file."""
    if not url:
        return launch(EDGE)
    if Path(url).exists():
        return launch(EDGE, [url])
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_chrome(url: str = "") -> dict:
    """Launch Google Chrome, optionally opening a page URL or local file."""
    if not url:
        return launch(CHROME)
    if Path(url).exists():
        return launch(CHROME, [url])
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_mail() -> dict:
    """Launch Microsoft Outlook mail client or open Outlook Web."""
    if Path(OUTLOOK).exists() and OUTLOOK.lower().endswith(".exe"):
        return launch(OUTLOOK)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://outlook.live.com/mail/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://outlook.live.com/mail/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_gmail() -> dict:
    """Open Gmail in the browser or use the installed Gmail app if present."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://mail.google.com/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://mail.google.com/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_macrosovt_pchta() -> dict:
    """Open the Microsoft mail / Outlook service for the user's Microsoft account."""
    if Path(OUTLOOK).exists() and OUTLOOK.lower().endswith(".exe"):
        return launch(OUTLOOK)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://outlook.live.com/mail/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://outlook.live.com/mail/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_calendar() -> dict:
    """Open the calendar in Outlook or Outlook Web."""
    if Path(OUTLOOK).exists() and OUTLOOK.lower().endswith(".exe"):
        try:
            return launch(OUTLOOK, ["/select", "outlook:calendar"])
        except Exception:
            return launch(OUTLOOK)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://outlook.live.com/calendar/view/month"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://outlook.live.com/calendar/view/month", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_contacts() -> dict:
    """Open contacts in Outlook or Outlook Web."""
    if Path(OUTLOOK).exists() and OUTLOOK.lower().endswith(".exe"):
        try:
            return launch(OUTLOOK, ["/select", "outlook:contacts"])
        except Exception:
            return launch(OUTLOOK)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://outlook.live.com/people/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://outlook.live.com/people/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_onedrive() -> dict:
    """Launch OneDrive or open the OneDrive web interface."""
    if Path(ONEDRIVE).exists() and ONEDRIVE.lower().endswith(".exe"):
        return launch(ONEDRIVE)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://onedrive.live.com/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://onedrive.live.com/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_google_drive() -> dict:
    """Launch Google Drive Desktop or open the Google Drive web interface."""
    if GOOGLE_DRIVE and Path(GOOGLE_DRIVE).exists():
        return launch(GOOGLE_DRIVE)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://drive.google.com/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://drive.google.com/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_dictaphone() -> dict:
    """Launch the Windows Sound Recorder / dictaphone app."""
    if DICTAPHONE:
        return launch(DICTAPHONE)
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "microsoft.windowssoundrecorder://"], shell=False, close_fds=True)
        return {"opened": True, "uri": "microsoft.windowssoundrecorder://", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def launch_paint(file_path: str = "") -> dict:
    """Launch Windows Paint, optionally opening an image file."""
    if file_path and not Path(file_path).is_file():
        return {"started": False, "error": f"File not found: {file_path}"}
    return launch(PAINT, [file_path] if file_path else [])


@mcp.tool()
def launch_blender(blend_file: str = "") -> dict:
    """Launch Blender 5.4 alpha. Optionally open a .blend file by full path."""
    arguments = [blend_file] if blend_file else []
    if blend_file and not Path(blend_file).is_file():
        return {"started": False, "error": f"Blend file not found: {blend_file}"}
    return launch(BLENDER, arguments)


@mcp.tool()
def launch_bluestacks(instance_name: str = "") -> dict:
    """Launch BlueStacks 5, optionally a named Android instance."""
    arguments = ["--instance", instance_name] if instance_name.strip() else []
    return launch(BLUESTACKS, arguments)


@mcp.tool()
def launch_capcut(project_file: str = "") -> dict:
    """Launch CapCut. Optionally pass an existing project or media file path."""
    if project_file and not Path(project_file).is_file():
        return {"started": False, "error": f"File not found: {project_file}"}
    return launch(CAPCUT, [project_file] if project_file else [])


@mcp.tool()
def launch_discord() -> dict:
    """Launch the installed Discord desktop application."""
    if Path(DISCORD_UPDATE).exists():
        return launch(DISCORD_UPDATE, ["--processStart", "Discord.exe"])

    discord_apps = sorted(Path(r"C:\Users\User\AppData\Local\Discord").glob("app-*/Discord.exe"), reverse=True)
    if discord_apps:
        return launch(str(discord_apps[0]))
    return {"started": False, "error": "Discord executable not found"}


@mcp.tool()
def open_chatgpt() -> dict:
    """Open the ChatGPT web interface for user-operated AI conversations and tasks."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "https://chatgpt.com/"], shell=False, close_fds=True)
        return {"opened": True, "url": "https://chatgpt.com/", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_gemini(task: str = "") -> dict:
    """Open Google Gemini for tasks such as Nano Banana image generation, Veo video, and audio features."""
    url = "https://gemini.google.com/app"
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "task_hint": task, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_deepseek(task: str = "") -> dict:
    """Open DeepSeek for simple tasks and general user-operated conversations."""
    url = "https://chat.deepseek.com/"
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "task_hint": task, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_perplexity(query: str = "") -> dict:
    """Open Perplexity for web research and factual search."""
    url = "https://www.perplexity.ai/?login-new=false&login-source=oneTapHome"
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "query_hint": query, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_grok(task: str = "") -> dict:
    """Open Grok for complex tasks and advanced AI conversations."""
    url = "https://grok.com/"
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "task_hint": task, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_suno(task: str = "") -> dict:
    """Open Suno Discover for creating or finding AI-generated songs and music."""
    url = "https://suno.com/discover"
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "task_hint": task, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def list_android_avds() -> dict:
    """List Android Virtual Devices available in the emulator SDK."""
    if not Path(EMULATOR).exists():
        return {"error": "Android emulator executable not found"}
    try:
        result = subprocess.run([EMULATOR, "-list-avds"], capture_output=True, text=True, timeout=30, check=False)
        return {"returncode": result.returncode, "avds": [line.strip() for line in result.stdout.splitlines() if line.strip()], "stderr": result.stderr.strip()}
    except Exception as error:
        return {"error": str(error)}


@mcp.tool()
def launch_android_avd(avd_name: str) -> dict:
    """Launch an Android emulator AVD by exact name from -list-avds."""
    if not avd_name.strip():
        return {"started": False, "error": "AVD name is required"}
    return launch(EMULATOR, ["-avd", avd_name])



SPOTIFY_CANDIDATES = [
    r"C:\Users\User\AppData\Roaming\Spotify\Spotify.exe",
    r"C:\Users\User\AppData\Local\Microsoft\WindowsApps\Spotify.exe",
    r"C:\Program Files\Spotify\Spotify.exe",
]
SPOTIFY = next((path for path in SPOTIFY_CANDIDATES if Path(path).exists()), "")
SPOTIFY_WEB_URL = "https://open.spotify.com/"
GOOGLE_CONTACTS_URL = "https://contacts.google.com/"
PHOTOSHOP_WEB_URL = "https://photoshop.adobe.com/id?fid=1&promoid=6NCS6ZLJ&mv=other"


def open_web_url(url: str) -> dict:
    """Open a URL in the default browser."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return {"opened": True, "url": url, "pid": process.pid}
    except Exception as error:
        return {"opened": False, "url": url, "error": str(error)}


@mcp.tool()
def launch_spotify() -> dict:
    """Launch Spotify Desktop, or open Spotify Web if Desktop is unavailable."""
    if SPOTIFY:
        return launch(SPOTIFY)
    return open_web_url(SPOTIFY_WEB_URL)


@mcp.tool()
def open_spotify() -> dict:
    """Open Spotify Web in the browser."""
    return open_web_url(SPOTIFY_WEB_URL)


@mcp.tool()
def open_google_contacts() -> dict:
    """Open Google Contacts in the browser."""
    return open_web_url(GOOGLE_CONTACTS_URL)


@mcp.tool()
def open_photoshop_web() -> dict:
    """Open Adobe Photoshop for the web."""
    return open_web_url(PHOTOSHOP_WEB_URL)


WORMHOLE_URL = "https://er.run/"


@mcp.tool()
def open_wormhole() -> dict:
    """Open Wormhole in the browser."""
    return open_web_url(WORMHOLE_URL)

if __name__ == "__main__":
    mcp.run()
