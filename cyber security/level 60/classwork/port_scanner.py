import socket

target = input("Enter IP address: ")
ports = [53, 22, 80, 443, 3000, 5432, 8000, 445, 135]

for port in ports:
    client = socket.socket(socket.AF_INTET, socket.SOCK_STREAM)
    client.settimeout(1)
    result = client.connect_ex((target, port))
    if result == 0:
        print(f"Port {port}: open!")
    else:
        print(f"Port {port}: unreachable!")
    client.close()