
import socket

HOST = "127.0.0.1"
PORT = 5001

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind((HOST, PORT))

print("NetPilot AI UDP Server Started")
print(f"Listening on {HOST}:{PORT}")

while True:
    data, address = server.recvfrom(1024)

    message = data.decode()

    print(f"Received from {address}: {message}")

    server.sendto(b"UDP response received!", address)
