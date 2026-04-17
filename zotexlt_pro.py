import os
import importlib.util

def check_and_install():
    print("Checking dependencies...\n")

    packages = ["phonenumbers", "pyfiglet", "colorama", "holehe", "requests"]

    for pkg in packages:
        if importlib.util.find_spec(pkg) is None:
            print(f"Installing {pkg}...")
            os.system(f"pip install {pkg}")

    # системные утилиты
    os.system("which curl > /dev/null || sudo apt install -y curl")
    os.system("which ab > /dev/null || sudo apt install -y apache2-utils")

    # maigret
    if not os.path.exists("maigret"):
        print("Installing Maigret...")
        os.system("git clone https://github.com/soxoj/maigret.git")

    print("\nAll tools ready!\n")

import os
import pyfiglet
import phonenumbers
import subprocess
from phonenumbers import geocoder, carrier, timezone
from colorama import init, Fore
from datetime import datetime

init(autoreset=True)

LOG = "zotex_log.txt"


def log(t):
    open(LOG, "a").write(f"{datetime.now()} | {t}\n")


def banner():
    os.system("clear")
    print(Fore.RED + pyfiglet.figlet_format("ZOTEX"))
    print("\033[90m" + pyfiglet.figlet_format("PRO"))

    print(Fore.CYAN + "=" * 60)
    print(Fore.YELLOW + " OSINT • PHONE • EMAIL • IP • STRESS SAFE TOOL")
    print(Fore.CYAN + "=" * 60)


# ===== PHONE =====
def phone():
    n = input(Fore.WHITE + "Phone (+code): ")
    try:
        p = phonenumbers.parse(n)
        print(Fore.GREEN + "\nRESULT")
        print(Fore.CYAN + "Country:", geocoder.description_for_number(p, "en"))
        print(Fore.CYAN + "Operator:", carrier.name_for_number(p, "en"))
        print(Fore.CYAN + "Timezone:", timezone.time_zones_for_number(p))
        log("phone " + n)
    except:
        print(Fore.RED + "Invalid number")


# ===== EMAIL =====
def email():
    e = input(Fore.WHITE + "Email: ")
    print(Fore.YELLOW + "\nRunning Holehe...\n")
    os.system(f"holehe {e}")
    log("email " + e)


# ===== USERNAME =====
def user():
    u = input(Fore.WHITE + "Username: ")
    print(Fore.YELLOW + "\nRunning Maigret...\n")
    os.system(f"maigret {u}")
    log("user " + u)


# ===== IP INFO =====
def ip():
    i = input(Fore.WHITE + "IP: ")
    print(Fore.YELLOW + "\nBasic IP info:\n")
    os.system(f"curl ipinfo.io/{i}")
    log("ip " + i)


# ===== SAFE STRESS TEST =====
def stress():
    url = input(Fore.WHITE + "URL (YOUR SERVER ONLY): ")
    print(Fore.RED + "\nStarting SAFE stress test...\n")
    os.system(f"ab -n 100 -c 5 {url}")
    log("stress " + url)


# ===== MENU =====
def menu():
    while True:
        banner()

        print(Fore.GREEN + "1 ➤ Телефонный докс")
        print(Fore.GREEN + "2 ➤ докс через почту")
        print(Fore.GREEN + "3 ➤ Докс по тг (2.0)")
        print(Fore.BLUE   + "4 ➤ Инфа по аипи")
        print(Fore.RED    + "5 ➤ DDos атака")
        print(Fore.WHITE  + "6 ➤ выход")

        c = input(Fore.CYAN + "\nSelect > ")

        if c == "1":
            phone()
        elif c == "2":
            email()
        elif c == "3":
            user()
        elif c == "4":
            ip()
        elif c == "5":
            stress()
        elif c == "6":
            break

        input(Fore.YELLOW + "\nPress Enter...")


if __name__ == "__main__":
    check_and_install()
    menu()

