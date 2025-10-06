import sys
import os

def setup_windows_terminal():
    """
    Setup Windows terminal for better color support
    """
    if sys.platform.startswith('win'):
        # Enable ANSI escape sequences in Windows 10 version 1511 and later
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except:
            # For older Windows versions, we rely on colorama
            pass

def check_python_version():
    """
    Check if Python version meets minimum requirements
    """
    if sys.version_info < (3, 6):
        print("Python 3.6 or higher is required")
        return False
    return True

def clear_screen():
    """
    Cross-platform screen clearing
    """
    os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    setup_windows_terminal()
    if not check_python_version():
        input("Press Enter to continue...")
        sys.exit(1)