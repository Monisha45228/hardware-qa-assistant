
import requests
from backend.tool_router import select_tools
from backend.command_executor import execute_tool

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:0.5b"

def generate_answer(question, hardware_info):
    selected_tools = select_tools(question)

    tool_results = {}

    for tool in selected_tools:
        tool_results[tool] = execute_tool(tool)

    prompt = f"""
You are a Linux Hardware Assistant.

User question: {question}

General hardware information:
{hardware_info}

Live system inspection results:
{tool_results}

Instructions:
1. Answer in simple English.
2. Use live inspection results when available.
3. Never invent hardware specifications.
4. If information is missing, clearly say "I don't know".
5. Explain technical terms simply.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()
        return response.json().get("response", "No answer received.")

    except requests.exceptions.RequestException as error:
        return f"AI connection error: {error}"