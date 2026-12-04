import os
import shutil
import subprocess
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("dev-tools")
DOCKER_DESKTOP = os.getenv("DOCKER_DESKTOP_PATH", r"C:\Program Files\Docker\Docker\Docker Desktop.exe")
JAVA = os.getenv("JAVA_PATH", "")
JAVAC = os.getenv("JAVAC_PATH", "")


def run_command(command: list[str], timeout: int = 120) -> dict:
    executable = shutil.which(command[0])
    if not executable:
        return {"returncode": -1, "stdout": "", "stderr": f"Executable not found: {command[0]}"}
    try:
        result = subprocess.run([executable, *command[1:]], capture_output=True, text=True, timeout=timeout, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except subprocess.TimeoutExpired:
        return {"returncode": -1, "stdout": "", "stderr": "Command timed out"}


@mcp.tool()
def node_status() -> dict:
    """Check Node.js and npm versions."""
    return {"node": run_command(["node", "--version"]), "npm": run_command(["npm", "--version"])}


@mcp.tool()
def language_status() -> dict:
    """Check Java, JavaScript/Node.js, and Python runtimes and Python packages."""
    java = subprocess.run([JAVA, "-version"], capture_output=True, text=True, timeout=30, check=False) if JAVA and Path(JAVA).exists() else None
    return {
        "java": {"installed": bool(java), "compiler_available": bool(JAVAC), "output": (java.stderr.strip() if java else "JRE found but JDK compiler javac is not installed")},
        "javascript": {"node": run_command(["node", "--version"]), "npm": run_command(["npm", "--version"])},
        "python": {"python": run_command(["python", "--version"]), "pip": run_command(["pip", "--version"])},
    }


@mcp.tool()
def run_javascript_file(file_path: str, arguments: list[str] | None = None) -> dict:
    """Run a JavaScript .js file with Node.js."""
    file = Path(file_path)
    if not file.is_file():
        return {"returncode": -1, "stdout": "", "stderr": "JavaScript file not found"}
    return run_command(["node", str(file), *(arguments or [])])


@mcp.tool()
def run_python_file(file_path: str, arguments: list[str] | None = None) -> dict:
    """Run a Python .py file with the selected workspace Python."""
    file = Path(file_path)
    if not file.is_file():
        return {"returncode": -1, "stdout": "", "stderr": "Python file not found"}
    try:
        result = subprocess.run(["python", str(file), *(arguments or [])], cwd=str(file.parent), capture_output=True, text=True, timeout=300, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


@mcp.tool()
def run_java_jar(jar_path: str, arguments: list[str] | None = None) -> dict:
    """Run an already compiled Java JAR with the installed Java runtime."""
    jar = Path(jar_path)
    if not jar.is_file():
        return {"returncode": -1, "stdout": "", "stderr": "JAR file not found"}
    try:
        result = subprocess.run([JAVA, "-jar", str(jar), *(arguments or [])], cwd=str(jar.parent), capture_output=True, text=True, timeout=300, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


@mcp.tool()
def npm_run(project_directory: str, script: str = "") -> dict:
    """Run npm test, build, start, or another script in a project directory."""
    command = ["npm", "run", script] if script else ["npm", "run"]
    try:
        result = subprocess.run(command, cwd=project_directory, capture_output=True, text=True, timeout=300, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


@mcp.tool()
def launch_docker_desktop() -> dict:
    """Launch Docker Desktop on Windows."""
    try:
        process = subprocess.Popen([DOCKER_DESKTOP], close_fds=True)
        return {"started": True, "pid": process.pid, "path": DOCKER_DESKTOP}
    except Exception as error:
        return {"started": False, "error": str(error)}


@mcp.tool()
def docker_status() -> dict:
    """Check Docker CLI and Docker Engine status."""
    return run_command(["docker", "info", "--format", "{{json .ServerVersion}}"])


@mcp.tool()
def docker_compose(project_directory: str, action: str = "up", detached: bool = True) -> dict:
    """Run Docker Compose action: up, down, ps, logs, build, or restart."""
    allowed = {"up", "down", "ps", "logs", "build", "restart"}
    action = action.lower().strip()
    if action not in allowed:
        return {"returncode": -1, "stdout": "", "stderr": "Unsupported Compose action"}
    command = ["docker", "compose", action]
    if action == "up" and detached:
        command.append("-d")
    try:
        result = subprocess.run(command, cwd=project_directory, capture_output=True, text=True, timeout=300, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


@mcp.tool()
def docker_build(project_directory: str, image_name: str, file: str = "Dockerfile") -> dict:
    """Build a Docker image from a project directory."""
    try:
        result = subprocess.run(["docker", "build", "-f", file, "-t", image_name, "."], cwd=project_directory, capture_output=True, text=True, timeout=600, check=False)
        return {"returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except Exception as error:
        return {"returncode": -1, "stdout": "", "stderr": str(error)}


if __name__ == "__main__":
    mcp.run()
