
import socket
import time

HOST = "127.0.0.1"
PORT = 5001

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.settimeout(2)

message = "NetPilot UDP probe"

start_time = time.time()

client.sendto(message.encode(), (HOST, PORT))

try:
    response, address = client.recvfrom(1024)

    end_time = time.time()

    latency = (end_time - start_time) * 1000

    print("Server response:", response.decode())
    print(f"Latency: {latency:.2f} ms")

except socket.timeout:
    print("Packet lost or server not responding!")

client.close()
