import socket

# Common ports to scan (safe list)
COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 8080]

def get_ip(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"\n[✔] IP address of {domain} is: {ip}")
        return ip
    except socket.gaierror:
        print("[✘] Could not resolve domain")
        return None


def scan_ports(ip):
    print(f"\n🔍 Scanning common ports on {ip}...\n")

    for port in COMMON_PORTS:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)

            result = sock.connect_ex((ip, port))

            if result == 0:
                print(f"[OPEN] Port {port}")
            else:
                print(f"[CLOSED] Port {port}")

            sock.close()

        except:
            print(f"[ERROR] Port {port}")

    print("\n✅ Scan complete.\n")


def main():
    print("=== Simple Cyber Tool ===")
    domain = input("Enter website (e.g., example.com): ")

    ip = get_ip(domain)

    if ip:
        scan_ports(ip)


if __name__ == "__main__":
    main()