
from backend.command_executor import execute_tool

def test_cpu_tool():
    result = execute_tool("cpu")
    assert "output" in result

def test_memory_tool():
    result = execute_tool("memory")
    assert "output" in result

def test_invalid_tool():
    result = execute_tool("delete_files")
    assert "error" in result
    assert result["error"] == "Tool not allowed"