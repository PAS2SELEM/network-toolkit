import subprocess
import platform
def ping_host(host) :
    param = "-n" if platform.system() .lower() == "windows" else "-c"
    command = ["ping", param, "1", host]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode == 0:
        return f"{host} est joignable ✓"
    else:
        return f"{host} est injoignable ✗"
if __name__ == "__main__":
    print(ping_host("google.com"))