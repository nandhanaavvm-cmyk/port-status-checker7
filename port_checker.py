import socket

# Common port descriptions for reference
COMMON_PORTS = {
    22: "SSH (Secure Shell - remote login)",
    80: "HTTP (Unencrypted web traffic)",
    443: "HTTPS (Encrypted web traffic)"
}

def check_port(host, port):
    """Checks if a single TCP port is open on the target host."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        result = s.connect_ex((host, port))
        return result == 0

def parse_ports(port_input):
    """Parses a single port or a range (e.g., '20-25') up to 100 ports."""
    if "-" in port_input:
        parts = port_input.split("-")
        if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
            raise ValueError("Invalid range format. Use start-end (e.g., 20-25).")
        start, end = int(parts[0]), int(parts[1])
        if start > end or start < 1 or end > 65535:
            raise ValueError("Ports must be between 1 and 65535, with start <= end.")
        if (end - start + 1) > 100:
            raise ValueError("Range too large. You can scan at most 100 ports at a time.")
        return list(range(start, end + 1))
    else:
        if not port_input.isdigit():
            raise ValueError("Port must be a valid number.")
        port = int(port_input)
        if port < 1 or port > 65535:
            raise ValueError("Port must be between 1 and 65535.")
        return [port]

def main():
    print("--- TCP Port Status Checker ---")
    print("NOTE: Only scan systems you own (127.0.0.1) or have permission to test (scanme.nmap.org).\n")
    
    host = input("Enter target host (e.g., 127.0.0.1 or scanme.nmap.org): ").strip()
    port_input = input("Enter a port or range (e.g., 8000 or 20-25, max 100 ports): ").strip()

    # Validate and resolve hostname
    try:
        ip_address = socket.gethostbyname(host)
        print(f"\nScanning {host} ({ip_address})...")
    except socket.gaierror:
        print(f"\nError: Could not resolve hostname '{host}'. Please check the spelling and try again.")
        return

    # Parse port input
    try:
        ports = parse_ports(port_input)
    except ValueError as e:
        print(f"\nInput Error: {e}")
        return

    # Scan ports
    for port in ports:
        is_open = check_port(ip_address, port)
        status = "Open" if is_open else "Closed"
        note = f"  --> Note: {COMMON_PORTS[port]}" if port in COMMON_PORTS else ""
        print(f"Port {port}: {status}{note}")

if __name__ == "__main__":
    main()
