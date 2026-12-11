# TCP Port Status Checker

A lightweight Python utility using the built-in `socket` module to verify whether specific TCP ports (or small ranges of up to 100 ports) are open or closed on an authorized target host.

> **⚠️ Legal & Ethical Permission Note:**  
> This tool may **only** be used on systems you own (such as `127.0.0.1` / `localhost`) or systems where you have explicit permission to test (such as `scanme.nmap.org`). Unauthorized port scanning of external networks or devices is prohibited.

## Common Port Reference
- **Port 22 (SSH):** Used for secure remote command-line login and encrypted file transfers.
- **Port 80 (HTTP):** Used for standard, unencrypted web traffic.
- **Port 443 (HTTPS):** Used for encrypted, secure web traffic over TLS/SSL.

## How to Run
1. Ensure Python 3 is installed.
2. Run the script:
   ```bash
   python port_checker.py
