
#!/usr/bin/env python3

import os
import socket
import subprocess
from datetime import datetime

# Terminal colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
PURPLE = "\033[95m"
RESET = "\033[0m"


def clear():
    os.system("clear")


def banner():
    print(PURPLE + """
========================================
       CYBERSECURITY TOOLKIT
          TERMUX PYTHON
========================================
""" + RESET)


def ip_information():
    print(CYAN + "\nDEVICE INFORMATION" + RESET)
    print("Hostname:", socket.gethostname())
    print("Local IP:", socket.gethostbyname(socket.gethostname()))


def dns_lookup():
    domain = input("\nEnter domain (example.com): ").strip()

    try:
        result = socket.gethostbyname_ex(domain)
        print(GREEN + "\nDNS RESULTS:" + RESET)
        print("Domain:", result[0])
        print("IP addresses:", result[2])
    except socket.gaierror:
        print(RED + "DNS lookup failed." + RESET)


def ping_test():
    target = input("\nEnter domain or IP: ").strip()

    if not target:
        print(RED + "Please enter a target." + RESET)
        return

    print(YELLOW + "\nRunning ping test..." + RESET)

    try:
        subprocess.run(["ping", "-c", "4", target])
    except FileNotFoundError:
        print(RED + "Ping command not found." + RESET)


def port_check():
    target = input("\nEnter your own device or authorized lab host: ").strip()

    try:
        port = int(input("Enter TCP port: "))

        if not 1 <= port <= 65535:
            print(RED + "Invalid port number." + RESET)
            return

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)

        result = sock.connect_ex((target, port))
        sock.close()

        if result == 0:
            print(GREEN + f"Port {port} is OPEN." + RESET)
        else:
            print(RED + f"Port {port} is CLOSED or not responding." + RESET)

    except ValueError:
        print(RED + "Enter a valid port number." + RESET)
    except socket.gaierror:
        print(RED + "Could not resolve hostname." + RESET)
    except OSError as error:
        print(RED + f"Connection error: {error}" + RESET)


def system_information():
    print(CYAN + "\nSYSTEM INFORMATION" + RESET)
    print("Python version:", __import__("sys").version.split()[0])
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("Platform:", __import__("platform").platform())


def main():
    while True:
        clear()
        banner()

        print("1. IP Address Information")
        print("2. DNS Lookup")
        print("3. Ping Test")
        print("4. TCP Port Check")
        print("5. System Information")
        print("6. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            ip_information()
        elif choice == "2":
            dns_lookup()
        elif choice == "3":
            ping_test()
        elif choice == "4":
            port_check()
        elif choice == "5":
            system_information()
        elif choice == "6":
            print(GREEN + "\nExiting Cybersecurity Toolkit!" + RESET)
            break
        else:
            print(RED + "\nInvalid option!" + RESET)

        input("\nPress ENTER to continue...")


if __name__ == "__main__":
    main()
