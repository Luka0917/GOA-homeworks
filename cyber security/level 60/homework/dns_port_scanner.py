import socket

target = input("Enter domain or IP: ")

ip = socket.gethostbyname(target)
print(f"IP address: {ip}")
ports = [53, 22, 80, 443, 3000, 5432, 8000, 445, 135]

for port in ports:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1)
    result = client.connect_ex((ip, port))
    if result == 0:
        print(f"{port} is open!")
    else:
        print(f"{port} is closed!")
    client.close()