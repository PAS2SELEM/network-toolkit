import socket
def scan_ports(host, start_port=1,end_port=1024):
    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            open_ports.append(port)
    return open_ports
if __name__ == "__main__":
    host = "scanme.nmap.org"
    ports = scan_ports(host)
    if ports:
        for port in ports:
            print(f"Port {port} ouvert")
    else:
        print("Aucun port ouvert trouvé")