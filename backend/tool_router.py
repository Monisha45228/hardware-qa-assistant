
def select_tools(question):
    question = question.lower()
    tools = []

    if any(word in question for word in ["cpu", "processor", "core"]):
        tools.append("cpu")

    if any(word in question for word in ["ram", "memory"]):
        tools.append("memory")

    if any(word in question for word in ["disk", "storage", "ssd", "hdd"]):
        tools.append("storage")

    if any(word in question for word in ["gpu", "graphics", "display"]):
        tools.append("gpu")

    if any(word in question for word in ["usb", "pendrive"]):
        tools.append("usb")

    if any(word in question for word in ["ram slot", "ram upgrade", "maximum ram","max ram", "upgrade ram"]):
        tools.append("memory_details")

    return tools
