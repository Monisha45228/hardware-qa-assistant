
import subprocess
import shutil

ALLOWED_COMMANDS = {ALLOWED_COMMANDS = {
    "cpu": ["lscpu"],
    "memory": ["free", "-h"],
    "storage": ["lsblk", "-o", "NAME,SIZE,TYPE,MODEL,TRAN"],
    "gpu": ["lspci"],
    "usb": ["lsusb"],
    "memory_details": ["sudo", "dmidecode", "--type", "memory"],
}
}

def execute_tool(tool_name):
    if tool_name not in ALLOWED_COMMANDS:
        return {"error": "Tool not allowed"}

    command = ALLOWED_COMMANDS[tool_name]

    if not shutil.which(command[0]):
        return {"error": f"{command[0]} is not installed"}

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
            shell=False
        )

        if result.returncode != 0:
            return {"error": result.stderr.strip() or "Command failed"}

        return {"output": result.stdout}

    except subprocess.TimeoutExpired:
        return {"error": "Command timed out"}