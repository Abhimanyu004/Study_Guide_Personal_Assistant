"""
Study Guide Personal Assistant - Launcher
Checks system requirements, sets up the environment, and starts the app.
"""

import sys
import os
import subprocess
import time
import webbrowser
import platform
import shutil
from pathlib import Path

APP_NAME = "Study Guide Personal Assistant"
APP_PORT = 8501
APP_URL = f"http://localhost:{APP_PORT}"
MIN_PYTHON = (3, 8)
REQUIRED_PACKAGES = ["streamlit", "google-generativeai", "python-dotenv", "PyPDF2", "plotly"]
REQUIRED_ENV_VARS = ["GEMINI_API_KEY"]

# ANSI colors (disabled on Windows without ANSI support)
IS_WIN = platform.system() == "Windows"


def colored(text, color):
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "cyan": "\033[96m",
        "bold": "\033[1m",
        "reset": "\033[0m",
    }
    if IS_WIN:
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleMode(ctypes.windll.kernel32.GetStdHandle(-11), 7)
        except Exception:
            return text
    return f"{colors.get(color, '')}{text}{colors['reset']}"


def header(msg):
    print(f"\n{colored('=== ' + msg + ' ===', 'bold')}")


def ok(msg):
    print(f"  {colored('[OK]', 'green')} {msg}")


def warn(msg):
    print(f"  {colored('[WARN]', 'yellow')} {msg}")


def fail(msg):
    print(f"  {colored('[FAIL]', 'red')} {msg}")


def info(msg):
    print(f"  {colored('[INFO]', 'cyan')} {msg}")


def check_python_version():
    header("Checking Python Version")
    major, minor = sys.version_info[:2]
    version_str = f"{major}.{minor}.{sys.version_info[2]}"
    if (major, minor) < MIN_PYTHON:
        fail(f"Python {version_str} detected. Minimum required: {MIN_PYTHON[0]}.{MIN_PYTHON[1]}")
        fail("Please install a newer Python from https://python.org")
        return False
    ok(f"Python {version_str} — meets requirement (>= {MIN_PYTHON[0]}.{MIN_PYTHON[1]})")
    return True


def check_pip():
    header("Checking pip")
    if shutil.which("pip") or shutil.which("pip3"):
        ok("pip is available")
        return True
    # Try as module
    result = subprocess.run([sys.executable, "-m", "pip", "--version"],
                            capture_output=True, text=True)
    if result.returncode == 0:
        ok("pip available via python -m pip")
        return True
    fail("pip not found. Please install pip: https://pip.pypa.io/en/stable/installation/")
    return False


def get_project_root():
    """Return the project root directory containing main.py."""
    if getattr(sys, "frozen", False):
        # Running as a PyInstaller bundle — executable is inside dist/
        # Walk up from the executable until we find main.py
        candidate = Path(sys.executable).parent
        for _ in range(4):  # search up to 4 levels up
            if (candidate / "main.py").exists():
                return candidate
            candidate = candidate.parent
        # Fallback: use parent of dist/ (common structure)
        exe_dir = Path(sys.executable).parent
        if exe_dir.name == "dist":
            return exe_dir.parent
        return exe_dir
    return Path(__file__).parent


def check_venv(project_root: Path):
    header("Checking Virtual Environment")
    venv_path = project_root / "venv"
    if IS_WIN:
        python_bin = venv_path / "Scripts" / "python.exe"
        pip_bin = venv_path / "Scripts" / "pip.exe"
        activate = venv_path / "Scripts" / "activate.bat"
    else:
        python_bin = venv_path / "bin" / "python"
        pip_bin = venv_path / "bin" / "pip"
        activate = venv_path / "bin" / "activate"

    if not venv_path.exists():
        warn("Virtual environment not found. Creating it now...")
        result = subprocess.run([sys.executable, "-m", "venv", str(venv_path)],
                                capture_output=True, text=True)
        if result.returncode != 0:
            fail(f"Failed to create venv: {result.stderr}")
            return None, None
        ok(f"Virtual environment created at: {venv_path}")
    else:
        ok(f"Virtual environment found at: {venv_path}")

    if not python_bin.exists():
        fail(f"Python binary not found in venv: {python_bin}")
        return None, None

    return str(python_bin), str(pip_bin)


def check_requirements(pip_bin: str, project_root: Path):
    header("Checking Python Dependencies")
    req_file = project_root / "requirements.txt"
    if not req_file.exists():
        warn("requirements.txt not found — skipping dependency check")
        return True

    # Check which packages are missing
    missing = []
    for package in REQUIRED_PACKAGES:
        result = subprocess.run(
            [pip_bin, "show", package],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            missing.append(package)
        else:
            ok(f"{package} is installed")

    if missing:
        warn(f"Missing packages: {', '.join(missing)}")
        info("Installing missing requirements from requirements.txt...")
        result = subprocess.run(
            [pip_bin, "install", "-r", str(req_file)],
            capture_output=False, text=True
        )
        if result.returncode != 0:
            fail("Failed to install requirements. Run manually:")
            fail(f"  pip install -r {req_file}")
            return False
        ok("All requirements installed successfully")
    else:
        ok("All required packages are present")

    return True


def check_env_file(project_root: Path):
    header("Checking Environment Variables")
    env_file = project_root / ".env"

    if not env_file.exists():
        warn(".env file not found")
        info("Creating a template .env file for you...")
        with open(env_file, "w") as f:
            f.write("# Study Guide Personal Assistant - Environment Variables\n")
            f.write("# Fill in your API key below\n\n")
            f.write("GEMINI_API_KEY=your_gemini_api_key_here\n")
        warn(f".env file created at: {env_file}")
        warn("Please open it and add your GEMINI_API_KEY before running again.")
        return False

    # Parse .env file
    env_vars = {}
    with open(env_file, "r") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                env_vars[key.strip()] = value.strip()

    all_ok = True
    for var in REQUIRED_ENV_VARS:
        if var not in env_vars or not env_vars[var] or env_vars[var] == f"your_{var.lower()}_here":
            fail(f"Missing or placeholder value for: {var}")
            info(f"  Edit {env_file} and set {var}=<your_actual_key>")
            all_ok = False
        else:
            masked = env_vars[var][:6] + "..." + env_vars[var][-3:] if len(env_vars[var]) > 12 else "***"
            ok(f"{var} is set ({masked})")

    return all_ok


def check_main_file(project_root: Path):
    header("Checking Project Files")
    main_file = project_root / "main.py"
    if not main_file.exists():
        fail(f"main.py not found in {project_root}")
        fail("Make sure you are running this launcher from the project root directory.")
        return False
    ok("main.py found")
    return True


def find_streamlit(pip_bin: str, venv_python: str):
    """Return the path to the streamlit executable inside the venv."""
    venv_dir = Path(pip_bin).parent
    streamlit_bin = venv_dir / ("streamlit.exe" if IS_WIN else "streamlit")
    if streamlit_bin.exists():
        return str(streamlit_bin)
    # Fallback: run as module
    return None


def start_app(venv_python: str, pip_bin: str, project_root: Path):
    header("Starting Application")
    streamlit_bin = find_streamlit(pip_bin, venv_python)
    main_py = project_root / "main.py"

    if streamlit_bin:
        cmd = [streamlit_bin, "run", str(main_py), "--server.port", str(APP_PORT),
               "--server.headless", "true"]
    else:
        cmd = [venv_python, "-m", "streamlit", "run", str(main_py),
               "--server.port", str(APP_PORT), "--server.headless", "true"]

    info(f"Running: {' '.join(cmd)}")
    info(f"App will be available at: {APP_URL}")
    print()

    # Open browser after a short delay in a thread
    import threading
    def open_browser():
        time.sleep(3)
        info(f"Opening browser at {APP_URL} ...")
        webbrowser.open(APP_URL)

    t = threading.Thread(target=open_browser, daemon=True)
    t.start()

    try:
        proc = subprocess.Popen(cmd, cwd=str(project_root))
        proc.wait()
    except KeyboardInterrupt:
        print(f"\n{colored('Shutting down...', 'yellow')}")
        proc.terminate()
        proc.wait()


def pause_on_error():
    """Keep terminal open on Windows so user can read the error."""
    if IS_WIN:
        input("\nPress Enter to exit...")


def main():
    print(colored(f"\n{'='*50}", "cyan"))
    print(colored(f"  {APP_NAME} - Launcher", "bold"))
    print(colored(f"{'='*50}", "cyan"))

    project_root = get_project_root()
    info(f"Project root: {project_root}")

    checks = [
        check_python_version(),
        check_pip(),
    ]

    if not all(checks):
        fail("Pre-flight checks failed. Please fix the issues above and try again.")
        pause_on_error()
        sys.exit(1)

    venv_python, pip_bin = check_venv(project_root)
    if not venv_python:
        fail("Could not set up virtual environment.")
        pause_on_error()
        sys.exit(1)

    if not check_requirements(pip_bin, project_root):
        fail("Dependency installation failed.")
        pause_on_error()
        sys.exit(1)

    if not check_env_file(project_root):
        warn("\nEnvironment variable issues detected.")
        warn("Please fix the .env file and re-run the launcher.")
        pause_on_error()
        sys.exit(1)

    if not check_main_file(project_root):
        pause_on_error()
        sys.exit(1)

    print(colored("\n  All checks passed! Starting the app...\n", "green"))
    start_app(venv_python, pip_bin, project_root)


if __name__ == "__main__":
    main()
