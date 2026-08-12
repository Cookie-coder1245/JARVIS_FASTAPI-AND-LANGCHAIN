from langchain_core.tools import tool
from datetime import datetime
import platform
import psutil
import sys
import subprocess
import webbrowser
from pathlib import Path
from rag.rag_chain import rag_tool
@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression and return the result."""

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)

    except Exception:
        return "I could not calculate that expression."


@tool
def current_datetime() -> str:
    """Get the current date and time of the computer running JARVIS."""

    now = datetime.now()

    return now.strftime("%Y-%m-%d %H:%M:%S")


@tool
def system_information() -> str:
    """Get basic system information including operating system, CPU, RAM, and Python version."""

    operating_system = platform.system()
    operating_system_version = platform.version()
    cpu = platform.processor()

    ram_gb = psutil.virtual_memory().total / (1024 ** 3)

    python_version = sys.version.split()[0]

    return (
        f"Operating System: {operating_system}\n"
        f"OS Version: {operating_system_version}\n"
        f"CPU: {cpu}\n"
        f"RAM: {ram_gb:.2f} GB\n"
        f"Python Version: {python_version}"
    )

@tool 
def web_search(query: str) -> str: 
    """Search the web for information about a given query.""" 
    return f"Searching the web for: {query}"

@tool 
def open_application(application: str) -> str:
    """Open an application installed on the Windows computer."""
    applications = { "notepad": "notepad.exe",
                      "calculator": "calc.exe", 
                      "chrome": "chrome.exe",
                        "vscode": "code.exe", } 
    app = application.lower().strip()
    if app not in applications:
         return f"I don't know how to open {application} yet."
    try: 
        subprocess.Popen(applications[app])
        return f"Opening {application}."
    except Exception as e:
        return f"I could not open {application}: {str(e)}"


@tool
def open_website(website: str) -> str:
    """Open a website in the default web browser."""

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "linkedin": "https://www.linkedin.com",
        "gmail": "https://mail.google.com",
        "chatgpt": "https://chatgpt.com",
    }

    site = website.lower().strip()

    if site not in websites:
        return f"I don't know the URL for {website}."

    try:
        webbrowser.open(websites[site])
        return f"Opening {website}."

    except Exception as e:
        return f"I could not open {website}: {str(e)}"



@tool
def read_file(file_path: str) -> str:
    """Read and return the contents of a text file on the computer."""

    try:
        path = Path(file_path)

        if not path.exists():
            return f"File not found: {file_path}"

        if not path.is_file():
            return f"This is not a file: {file_path}"

        content = path.read_text(encoding="utf-8")

        return content

    except Exception as e:
        return f"I could not read the file: {str(e)}"

@tool
def write_file(file_path: str, content: str) -> str:
    """Create a text file and write content into it."""

    try:
        path = Path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(
            content,
            encoding="utf-8"
        )

        return f"File created successfully: {file_path}"

    except Exception as e:
        return f"I could not create the file: {str(e)}"

@tool
def delete_file(file_path: str) -> str:
    """Delete a file from the computer. Use only when the user explicitly asks to delete it."""

    try:
        path = Path(file_path)

        if not path.exists():
            return f"File not found: {file_path}"

        if not path.is_file():
            return f"This is not a file: {file_path}"

        path.unlink()

        return f"File deleted successfully: {file_path}"

    except Exception as e:
        return f"I could not delete the file: {str(e)}"

tools = [
    calculator,
    current_datetime,
    system_information,
    web_search,
    open_application,
    open_website,
    read_file,
    write_file,
    delete_file,
    rag_tool
]


