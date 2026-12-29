# 🛡️ CyberGuard — Termux Cybersecurity Toolkit

\<p align="center">   \<img src="[https://img.shields.io/badge/CyberGuard-Security_Toolkit-00C853?style=for-the-badge&logo=shield&logoColor=white](https://img.shields.io/badge/CyberGuard-Security_Toolkit-00C853?style=for-the-badge\&logo=shield\&logoColor=white)" alt="CyberGuard">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/Platform-Android-green?style=for-the-badge&logo=android](https://img.shields.io/badge/Platform-Android-green?style=for-the-badge\&logo=android)" alt="Android">   \<img src="[https://img.shields.io/badge/Environment-Termux-black?style=for-the-badge](https://img.shields.io/badge/Environment-Termux-black?style=for-the-badge)" alt="Termux"> \</p>

\<p align="center">   \*\*A powerful, beginner-friendly cybersecurity and network diagnostic toolkit built with Python for Termux on Android.\*\* \</p>

\<p align="center">   \<a href="[https://github.com/sadiq48/CyberGuard](https://github.com/sadiq48/CyberGuard)">Repository\</a> •   \<a href="#features">Features\</a> •   \<a href="#installation">Installation\</a> •   \<a href="#usage">Usage\</a> \</p>

---

## 🚀 About CyberGuard

CyberGuard is a Python-based cybersecurity toolkit designed to bring useful network diagnostic and system information tools directly to your Android device through Termux.

It provides a simple, colourful terminal interface with multiple utilities for learning networking, troubleshooting connections and performing authorized security checks.

## ✨ Features

| No. | Feature                 | Description                                       |
| --- | ----------------------- | ------------------------------------------------- |
| 01  | IP Information          | Display local IP and hostname                     |
| 02  | DNS Lookup              | Resolve domain names into IP addresses            |
| 03  | Ping Test               | Test network connectivity                         |
| 04  | TCP Port Checker        | Check a specified TCP port                        |
| 05  | System Information      | Display device and Python information             |
| 06  | Traceroute              | Examine network routing paths                     |
| 07  | HTTP Header Checker     | Inspect website HTTP response headers             |
| 08  | SSL Certificate Checker | Inspect HTTPS certificate information             |
| 09  | MAC Information         | Display available network interface MAC addresses |

## 📱 Requirements

- Android device
- Termux terminal
- Python 3
- Internet connection for online network checks

## ⚙️ Installation

### 1. Update Termux

```bash
pkg update && pkg upgrade -y
```

### 2. Install required packages

```bash
pkg install python git traceroute -y
```

### 3. Clone CyberGuard

```bash
git clone https://github.com/sadiq48/CyberGuard.git
```

### 4. Enter the project directory

```bash
cd CyberGuard
```

### 5. Run CyberGuard

```bash
python cyberguard.py
```

## 🖥️ Usage

After launching CyberGuard, the main menu provides these options:

```text
===============================================
                 CYBERGUARD
             SECURITY TOOLKIT
===============================================

  [1] IP Address Information
  [2] DNS Lookup
  [3] Ping Test
  [4] TCP Port Check
  [5] System Information
  [6] Traceroute
  [7] HTTP Header Checker
  [8] SSL Certificate Checker
  [9] MAC Address Information
  [0] Exit

===============================================
  Select option >>>
```

Choose the feature you want and follow the instructions displayed in the terminal.

## 📂 Project Structure

```text
CyberGuard/
│
├── cyberguard.py
├── README.md
└── LICENSE
```

## 📸 Screenshots

Screenshots of the CyberGuard terminal interface and its features will be added here.

## 🔐 Security and Privacy

CyberGuard is designed for educational purposes, networking practice and authorized security testing.

- Only test systems you own or have permission to assess.
- Do not use network diagnostic tools to disrupt other systems.
- Respect privacy and applicable cybersecurity laws.
- Network information may vary depending on Android and Termux permissions.

## 🛠️ Technologies Used

- Python 3
- Termux
- Socket Programming
- Subprocess
- SSL/TLS
- HTTP Requests
- Linux Networking Utilities

## 👨‍💻 Developer

**Developer:** Sadiq

**GitHub:** [@sadiq48](https://github.com/sadiq48)

**Project:** CyberGuard

**Repository:** [github.com/sadiq48/CyberGuard](https://github.com/sadiq48/CyberGuard)

---

## ⭐ Support the Project

If you find CyberGuard useful:

- Give the repository a ⭐ Star.
- Share the project with other learners.
- Report bugs and suggest improvements.

\<p align="center">   \*\*CYBERGUARD — LEARN • EXPLORE • SECURE\*\* \</p>

\<p align="center">   Made with ❤️ using Python and Termux. \</p>
