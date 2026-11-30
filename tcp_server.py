
import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print("NetPilot AI TCP Server Started")
print(f"Listening on {HOST}:{PORT}")

while True:
    connection, address = server.accept()

    print(f"Client connected: {address}")

    data = connection.recv(1024)

    if data:
        message = data.decode()
        print("Received:", message)

        connection.sendall(b"TCP connection successful!")

    connection.close()
