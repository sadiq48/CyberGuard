
#!/usr/bin/env python3

import os
import sys
import ssl
import socket
import subprocess
import platform
import urllib.request
import urllib.error
import ipaddress
from datetime import datetime
from urllib.parse import urlparse

# ==========================================
# CYBERGUARD PROFESSIONAL TERMINAL COLORS
# ==========================================

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
PURPLE = "\033[95m"
BLUE = "\033[94m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"


def clear():
    os.system("clear")


def banner():
    print(PURPLE + BOLD + r"""
   ____  __   __ ____  _____ ____
  / ___| \ \ / /| __ )| ____|  _ \
 | |      \ V / |  _ \|  _| | |_) |
 | |___    | |  | |_) | |___|  _ <
  \____|   |_|  |____/|_____|_| \_\

       [ CYBERGUARD TOOLKIT ]
       [ TERMUX SECURITY EDITION ]
""" + RESET)

    print(CYAN + "=" * 48 + RESET)
    print(GREEN + "    Created by Abubakar cybersecurity KD" + RESET)
    print(CYAN + "=" * 48 + RESET)


def heading(title):
    print(CYAN + BOLD + "\n[+] " + title + RESET)
    print(YELLOW + "-" * 45 + RESET)


def get_target(prompt):
    target = input(prompt).strip()

    if not target or any(c.isspace() for c in target):
        print(RED + "Invalid target." + RESET)
        return None

    return target


# ==========================================
# 1. IP ADDRESS INFORMATION
# ==========================================

def ip_information():
    heading("IP ADDRESS INFORMATION")

    print("Hostname:", socket.gethostname())

    try:
        addresses = socket.getaddrinfo(
            socket.gethostname(), None,
            socket.AF_INET
        )

        unique_ips = sorted({
            item[4][0] for item in addresses
        })

        for ip in unique_ips:
            print(GREEN + "Local IP: " + ip + RESET)

    except socket.gaierror:
        print(RED + "Could not obtain local IP." + RESET)


# ==========================================
# 2. DNS LOOKUP
# ==========================================

def dns_lookup():
    heading("DNS LOOKUP")

    domain = get_target("Enter domain: ")

    if not domain:
        return

    try:
        result = socket.gethostbyname_ex(domain)

        print(GREEN + "\nDNS RESULTS" + RESET)
        print("Hostname:", result[0])
        print("Aliases:", result[1])
        print("IP addresses:", result[2])

    except socket.gaierror:
        print(RED + "DNS lookup failed." + RESET)


# ==========================================
# 3. PING TEST
# ==========================================

def ping_test():
    heading("PING TEST")

    target = get_target("Enter domain or IP: ")

    if not target:
        return

    print(YELLOW + "\nRunning ping test..." + RESET)

    try:
        subprocess.run(
            ["ping", "-c", "4", target],
            check=False
        )
    except FileNotFoundError:
        print(RED + "Ping command not found." + RESET)


# ==========================================
# 4. TCP PORT CHECK
# ==========================================

def port_check():
    heading("TCP PORT CHECK")

    target = get_target(
        "Enter your own device or authorized lab host: "
    )

    if not target:
        return

    try:
        port = int(input("Enter TCP port: "))

        if not 1 <= port <= 65535:
            print(RED + "Invalid port." + RESET)
            return

        with socket.create_connection(
            (target, port), timeout=3
        ):
            print(GREEN + f"Port {port} is OPEN." + RESET)

    except ValueError:
        print(RED + "Enter a valid port number." + RESET)

    except OSError:
        print(RED + "Port is closed or not responding." + RESET)


# ==========================================
# 5. SYSTEM INFORMATION
# ==========================================

def system_information():
    heading("SYSTEM INFORMATION")

    print("Python:", sys.version.split()[0])
    print("Platform:", platform.platform())
    print("System:", platform.system())
    print("Architecture:", platform.machine())
    print("Date:", datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    ))


# ==========================================
# 6. TRACEROUTE
# ==========================================

def traceroute():
    heading("TRACEROUTE")

    target = get_target("Enter destination domain or IP: ")

    if not target:
        return

    command = "traceroute"

    try:
        result = subprocess.run(
            [command, "-m", "15", "-w", "2", target],
            capture_output=True,
            text=True,
            timeout=45
        )

        print(result.stdout)

        if result.stderr:
            print(YELLOW + result.stderr + RESET)

    except FileNotFoundError:
        print(RED + "Traceroute is not installed." + RESET)
        print("Install it using: pkg install traceroute")

    except subprocess.TimeoutExpired:
        print(RED + "Traceroute timed out." + RESET)


# ==========================================
# 7. HTTP HEADER CHECKER
# ==========================================

def http_header_checker():
    heading("HTTP HEADER CHECKER")

    url = input("Enter website URL: ").strip()

    if not url:
        print(RED + "Enter a website." + RESET)
        return

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print(RED + "Invalid HTTP/HTTPS URL." + RESET)
        return

    try:
        request = urllib.request.Request(
            url,
            method="HEAD",
            headers={"User-Agent": "CyberGuard/1.0"}
        )

        with urllib.request.urlopen(
            request, timeout=10
        ) as response:

            print(GREEN + "\nHTTP RESPONSE" + RESET)
            print("Status:", response.status)

            for key, value in response.headers.items():
                print(f"{key}: {value}")

    except urllib.error.HTTPError as error:
        print(YELLOW + f"HTTP status: {error.code}" + RESET)

        for key, value in error.headers.items():
            print(f"{key}: {value}")

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print(RED + f"Request failed: {error}" + RESET)


# ==========================================
# 8. SSL CERTIFICATE CHECKER
# ==========================================

def ssl_checker():
    heading("SSL CERTIFICATE CHECKER")

    host = get_target("Enter HTTPS domain: ")

    if not host:
        return

    host = host.removeprefix("https://").split("/")[0]

    if ":" in host and not host.startswith("["):
        print(RED + "Enter a hostname without a port." + RESET)
        return

    try:
        context = ssl.create_default_context()

        with socket.create_connection(
            (host, 443), timeout=5
        ) as connection:

            with context.wrap_socket(
                connection,
                server_hostname=host
            ) as secure_socket:

                cert = secure_socket.getpeercert()

                print(GREEN + "\nSSL CERTIFICATE DETAILS" + RESET)
                print("Subject:", cert.get("subject"))
                print("Issuer:", cert.get("issuer"))
                print("Valid from:", cert.get("notBefore"))
                print("Valid until:", cert.get("notAfter"))
                print("TLS version:", secure_socket.version())

                print(GREEN + "\nCertificate verification successful." + RESET)

    except (OSError, ssl.SSLError, ValueError) as error:
        print(RED + f"SSL check failed: {error}" + RESET)


# ==========================================
# 9. MAC ADDRESS INFORMATION
# ==========================================

def mac_information():
    heading("MAC ADDRESS INFORMATION")

    network_path = "/sys/class/net"

    if not os.path.isdir(network_path):
        print(RED + "Network interface information unavailable." + RESET)
        return

    try:
        interfaces = os.listdir(network_path)

        for interface in sorted(interfaces):
            address_file = os.path.join(
                network_path, interface, "address"
            )

            try:
                with open(address_file, "r") as file:
                    mac = file.read().strip()

                print(CYAN + "\nInterface: " + interface + RESET)
                print("MAC Address:", mac)

            except OSError:
                print(YELLOW + "Could not read " + interface + RESET)

    except OSError as error:
        print(RED + f"Error: {error}" + RESET)


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:
        clear()
        banner()

        print(YELLOW + BOLD + "\n  MAIN MENU\n" + RESET)

        menu = [
            ("1", "IP Address Information", GREEN),
            ("2", "DNS Lookup", CYAN),
            ("3", "Ping Test", YELLOW),
            ("4", "TCP Port Check", PURPLE),
            ("5", "System Information", BLUE),
            ("6", "Traceroute", GREEN),
            ("7", "HTTP Header Checker", CYAN),
            ("8", "SSL Certificate Checker", PURPLE),
            ("9", "MAC Address Information", YELLOW),
            ("0", "Exit CyberGuard", RED)
        ]

        for number, name, color in menu:
            print(color + BOLD + f"  [{number}] " + RESET + name)

        print(CYAN + "\n" + "=" * 48 + RESET)

        choice = input(
            YELLOW + BOLD + "\n  Select option >>> " + RESET
        ).strip()

        functions = {
            "1": ip_information,
            "2": dns_lookup,
            "3": ping_test,
            "4": port_check,
            "5": system_information,
            "6": traceroute,
            "7": http_header_checker,
            "8": ssl_checker,
            "9": mac_information
        }

        if choice == "0":
            print(GREEN + "\nExiting CyberGuard. Stay secure!" + RESET)
            break

        elif choice in functions:
            functions[choice]()

        else:
            print(RED + "\nInvalid option!" + RESET)

        input(YELLOW + "\nPress ENTER to continue..." + RESET)


if __name__ == "__main__":
    main()
