
import platform
import psutil
import shutil
import subprocess

def get_hardware_info():

    info = {}

    # Operating System
    info["Operating System"] = platform.platform()
    info["Processor"] = platform.processor()

    # CPU Information
    info["CPU Cores"] = psutil.cpu_count(logical=False)
    info["Logical CPUs"] = psutil.cpu_count(logical=True)

    # RAM Information
    memory = psutil.virtual_memory()

    info["Total RAM (GB)"] = round(
        memory.total / (1024 ** 3), 2
    )

    info["Available RAM (GB)"] = round(
        memory.available / (1024 ** 3), 2
    )

    # Disk Information
    disk = psutil.disk_usage("/")

    info["Total Disk (GB)"] = round(
        disk.total / (1024 ** 3), 2
    )

    info["Free Disk (GB)"] = round(
        disk.free / (1024 ** 3), 2
    )

    # GPU Information
    if shutil.which("lspci"):
        try:
            result = subprocess.run(
                ["lspci"],
                capture_output=True,
                text=True,
                timeout=5,
                check=False
            )

            gpu_lines = [
                line for line in result.stdout.splitlines()
                if "VGA" in line or "3D controller" in line
            ]

            info["GPU"] = (
                gpu_lines if gpu_lines
                else ["GPU information not detected"]
            )

        except subprocess.TimeoutExpired:
            info["GPU"] = ["GPU detection timed out"]
    else:
        info["GPU"] = ["lspci is not installed"]

    return info