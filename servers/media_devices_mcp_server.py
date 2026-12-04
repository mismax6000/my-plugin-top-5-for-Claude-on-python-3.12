import subprocess
import platform
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("media-devices")


def powershell_json(script: str) -> dict:
    try:
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


@mcp.tool()
def media_device_status() -> dict:
    """List camera and microphone devices currently recognized by Windows."""
    script = "Get-CimInstance Win32_PnPEntity | Where-Object { $_.Name -match 'microphone|camera|webcam|microfone' } | Select-Object Name,Status | ConvertTo-Json -Compress"
    return powershell_json(script)


@mcp.tool()
def open_microphone_privacy_settings() -> dict:
    """Open Windows microphone privacy settings."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "ms-settings:privacy-microphone"], close_fds=True)
        return {"opened": True, "setting": "microphone", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_camera_privacy_settings() -> dict:
    """Open Windows camera privacy settings."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "ms-settings:privacy-webcam"], close_fds=True)
        return {"opened": True, "setting": "camera", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_camera_app() -> dict:
    """Open the Windows Camera application."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "microsoft.windows.camera:"] if platform.system() == "Windows" else ["cmd.exe", "/c", "start", "", "microsoft.windows.camera:"], close_fds=True)
        return {"opened": True, "application": "Windows Camera", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


@mcp.tool()
def open_sound_settings() -> dict:
    """Open Windows sound settings for microphone selection and volume."""
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", "ms-settings:sound"], close_fds=True)
        return {"opened": True, "setting": "sound", "pid": process.pid}
    except Exception as error:
        return {"opened": False, "error": str(error)}


if __name__ == "__main__":
    mcp.run()
