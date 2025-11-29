import os
import sys
import subprocess
import threading
import time
from colorama import Fore, Style, init

init(autoreset=True)

STATE_FILE = os.path.expanduser("~/.zyyrotermux/installed.txt")
PROMPT = "ZYYROTERMUX $ "

# --- Utility Functions ---
def typing(text, delay=0.03):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def splash_screen():
    print(Fore.GREEN + "WELCOME TO ZYYROTERMUX WAIT A MINUTES...\n" + Style.RESET_ALL)

# Loading animation for long installs
def loading_animation(stop_event, msg="Installing packages"):
    spinner = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
    idx = 0
    while not stop_event.is_set():
        print(f"\r{msg}... {spinner[idx % len(spinner)]}", end="")
        idx +=1
        time.sleep(0.1)
    print("\r" + " " * 50, end="\r")  # clear line

# --- Termux API ---
def check_termux_api():
    result = subprocess.run("which termux-notification", shell=True, stdout=subprocess.PIPE)
    if result.returncode != 0:
        typing(Fore.YELLOW + "Termux API not found. Installing..." + Style.RESET_ALL)
        subprocess.run("pkg install termux-api -y", shell=True)
    else:
        typing(Fore.GREEN + "Termux API found ✅" + Style.RESET_ALL)

def request_notification_permission():
    typing(Fore.CYAN + "\nPlease allow Termux to show notifications for updates..." + Style.RESET_ALL)
    input("Press Enter after granting permission...")
    subprocess.run('termux-notification --title "ZYYROTERMUX" --content "Notifications activated"', shell=True)

# --- Dependencies ---
def install_dependencies():
    required_pkgs = ["python", "git"]
    required_pip = ["colorama"]

    stop_event = threading.Event()
    thread = threading.Thread(target=loading_animation, args=(stop_event,))
    thread.start()

    # Install pkg
    for pkg in required_pkgs:
        result = subprocess.run(f"pkg list-installed | grep {pkg}", shell=True, stdout=subprocess.PIPE)
        if result.returncode != 0:
            subprocess.run(f"pkg install {pkg} -y", shell=True)

    # Install pip packages
    for pip_pkg in required_pip:
        try:
            __import__(pip_pkg)
        except ImportError:
            subprocess.run(f"pip install {pip_pkg}", shell=True)

    stop_event.set()
    thread.join()

# --- Main ---
def main():
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    
    if not os.path.exists(STATE_FILE):
        splash_screen()
        check_termux_api()
        request_notification_permission()
        install_dependencies()
        with open(STATE_FILE, "w") as f:
            f.write("installed")
        typing(Fore.GREEN + "\nSUCCESS ✓ All dependencies installed!" + Style.RESET_ALL)
        typing("You can now use ZYYROTERMUX commands.", 0.03)
    else:
        typing(Fore.GREEN + "All dependencies already installed. ✓", 0.03)

    # --- Optional: Start ZYYROTERMUX menu ---
    while True:
        print(Fore.CYAN + "\n=== ZYYROTERMUX Menu ===" + Style.RESET_ALL)
        print("1. Robot Android")
        print("2. Rainbow Theme")
        print("3. Cyber Theme")
        print("4. Matrix Theme")
        print("5. Neon Theme")
        print("6. Exit")
        choice = input(PROMPT)
        if choice == "1":
            print(Fore.GREEN + "[¬º-°]¬\n /|\\\n / \\" + Style.RESET_ALL)
        elif choice == "2":
            text = "ZYYROTERMUX"
            colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
            for i, char in enumerate(text):
                print(colors[i % len(colors)] + char, end="")
            print(Style.RESET_ALL)
        elif choice == "3":
            typing(Fore.CYAN + "Initializing Cyber Mode...", 0.07)
            typing(Fore.GREEN + "Access Granted!", 0.05)
        elif choice == "4":
            import random
            for _ in range(10):
                line = ''.join(random.choice("01") for _ in range(40))
                print(Fore.GREEN + line)
                time.sleep(0.1)
        elif choice == "5":
            text = "ZYYROTERMUX"
            colors = [Fore.MAGENTA, Fore.CYAN, Fore.YELLOW, Fore.RED, Fore.GREEN, Fore.BLUE]
            for i in range(3):
                for c in colors:
                    print(c + text)
                    time.sleep(0.2)
                    os.system("clear")
        elif choice == "6":
            typing("Exiting ZYYROTERMUX...", 0.03)
            break
        else:
            print(Fore.RED + "Pilihan tidak valid!" + Style.RESET_ALL)

if __name__ == "__main__":
    main()
