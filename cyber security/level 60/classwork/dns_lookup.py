import socket

domain = input("Enter domain: ")
print(socket.gethostbyname(domain))