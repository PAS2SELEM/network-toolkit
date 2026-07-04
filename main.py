import argparse
from tools.password import generate_password
from tools.ping import ping_host
from tools.portscan import scan_ports
def main():
    parser = argparse.ArgumentParser(description="Network Toolkit CLI")
    parser.add_argument("--tool", choices=["password", "ping", "portscan"], required=True, help="Outil à utiliser")
    parser.add_argument("--host", help="Hôte cible (pour ping et portscan)")
    parser.add_argument("--length", type=int, default=16, help="Longueur du mot de passe")
    args = parser.parse_args()
    if args.tool == "password":
        print(generate_password(length=args.length))
    elif args.tool =="ping":
        if args.host:
            print(ping_host(args.host))
        else:
            print("Erreur : --host requis pour le ping")
    elif args.tool == "portscan":
        if args.host:
            ports = scan_ports(args.host)
            if ports:
                for port in ports:
                    print(f"Port {port} ouvert")
            else:
                print("Aucun port ouvert trouvé")
        else:
            print("Erreur : --host requis pour le portscan")
if __name__ == "__main__":
    main()