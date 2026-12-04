import os
import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("virtualbox-pc")
VBOXMANAGE = os.getenv("VBOXMANAGE_PATH", r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe")
DEFAULT_VM = os.getenv("VBOX_DEFAULT_VM", "Claude VM")


def run_vbox(arguments: list[str], timeout: int = 120) -> dict:
    try:
        result = subprocess.run(
            [VBOXMANAGE, *arguments],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return {
            "returncode": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
        }
    except subprocess.TimeoutExpired:
        return {"returncode": -1, "stdout": "", "stderr": "Command timed out"}
    except FileNotFoundError:
        return {"returncode": -1, "stdout": "", "stderr": "VBoxManage executable not found"}


@mcp.tool()
def list_virtual_machines() -> dict:
    """List all registered VirtualBox virtual machines."""
    return run_vbox(["list", "vms"])


@mcp.tool()
def virtual_machine_status(vm_name: str = DEFAULT_VM) -> dict:
    """Show VirtualBox state and basic information for a VM."""
    state = run_vbox(["showvminfo", vm_name, "--machinereadable"])
    return {state_key: value for state_key, value in state.items()}


@mcp.tool()
def start_virtual_machine(vm_name: str = DEFAULT_VM, headless: bool = True) -> dict:
    """Start a VM, headless by default."""
    return run_vbox(["startvm", vm_name, "--type", "headless" if headless else "gui"])


@mcp.tool()
def stop_virtual_machine(vm_name: str = DEFAULT_VM, force: bool = False) -> dict:
    """Stop a VM gracefully, or force power off if requested."""
    return run_vbox(["controlvm", vm_name, "poweroff" if force else "acpipowerbutton"])


@mcp.tool()
def run_in_virtual_machine(command: list[str], vm_name: str = DEFAULT_VM, username: str = "", password: str = "") -> dict:
    """Run a command inside a VM through VirtualBox Guest Control. Guest Additions and credentials are required."""
    if not username or not password:
        return {"returncode": -1, "stdout": "", "stderr": "Guest username and password are required"}
    arguments = ["guestcontrol", vm_name, "run", "--username", username, "--password", password, "--", *command]
    return run_vbox(arguments, timeout=300)


@mcp.tool()
def create_virtual_machine_snapshot(vm_name: str = DEFAULT_VM, snapshot_name: str = "Claude snapshot") -> dict:
    """Create a snapshot of a VM before an important change."""
    return run_vbox(["snapshot", vm_name, "take", snapshot_name])


if __name__ == "__main__":
    mcp.run()
