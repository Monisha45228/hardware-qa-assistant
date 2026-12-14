
def get_recommendation(hardware, task):

    ram = hardware.get("Total RAM (GB)", 0)
    cpu_cores = hardware.get("CPU Cores", 0)

    task = task.lower()

    if "machine learning" in task or "deep learning" in task:
        if ram >= 16:
            return "Your system is suitable for basic machine learning work. Larger models may need a dedicated GPU."
        else:
            return "Your RAM is limited for machine learning. You can try small datasets and beginner-level models."

    elif "programming" in task or "python" in task:
        if ram >= 8:
            return "Your system is suitable for Python programming and general development."
        else:
            return "Your system can handle basic Python programming, but avoid running too many applications simultaneously."

    elif "multitasking" in task:
        if ram >= 16:
            return "Your system should handle multitasking comfortably."
        else:
            return "Your RAM is limited for heavy multitasking. Close unnecessary applications."

    elif "gaming" in task:
        return "Gaming performance depends on your GPU, processor and available RAM. More GPU details are needed for an accurate recommendation."

    else:
        return "I don't have a specific recommendation for this task yet."
