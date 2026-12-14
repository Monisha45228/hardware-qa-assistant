
# Linux Hardware Q&A Assistant

An AI-powered chatbot that answers questions about a Linux computer's hardware using real system information.

## Features

- CPU information using lscpu
- RAM and memory usage using free
- Storage information using lsblk
- GPU information using lspci
- USB device information using lsusb
- Local AI responses using Ollama and Qwen 2.5
- Hardware recommendations
- Allow-listed, read-only command execution
- Basic automated security tests

## Technologies Used

- Python
- Streamlit
- Ollama
- Qwen 2.5 (0.5B)
- Psutil
- Linux commands
- Pytest

## Installation

Install the Python dependencies:

    pip install -r requirements.txt

Install Ollama and download the model:

    ollama pull qwen2.5:0.5b

Start Ollama, then run:

    streamlit run app.py

Open http://localhost:8501 in your browser.

## Security

Only predefined commands are allowed.
Shell execution is disabled.
Command execution has a timeout.
Unknown tool names are rejected.

## Limitations

Some hardware details require administrator permissions.
VirtualBox may expose virtual hardware instead of physical laptop specifications.
Maximum RAM capacity and available motherboard slots may not be accessible.

## Future Improvements

- More accurate hardware parsing
- Improved AI tool selection
- Conversation follow-up support
- Cross-distribution compatibility
- Additional automated tests
