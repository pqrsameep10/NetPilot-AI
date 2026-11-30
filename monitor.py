
import socket
import time
import statistics

UDP_HOST = "127.0.0.1"
UDP_PORT = 5001

TCP_HOST = "127.0.0.1"
TCP_PORT = 5000

TOTAL_PACKETS = 20

# Create UDP socket
udp_client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

udp_client.settimeout(1)

latencies = []
sent_packets = 0
received_packets = 0

print("NetPilot AI Network Monitor")
print("--------------------------")

# Send UDP probes
for i in range(TOTAL_PACKETS):

    message = f"Probe {i + 1}"

    start = time.perf_counter()

    udp_client.sendto(
        message.encode(),
        (UDP_HOST, UDP_PORT)
    )

    sent_packets += 1

    try:
        response, address = udp_client.recvfrom(1024)

        end = time.perf_counter()

        latency = (end - start) * 1000

        latencies.append(latency)
        received_packets += 1

        print(f"Probe {i + 1}: {latency:.2f} ms")

    except socket.timeout:
        print(f"Probe {i + 1}: Timeout")

    time.sleep(0.1)

udp_client.close()

# Calculate network statistics
if latencies:
    average_latency = statistics.mean(latencies)

    if len(latencies) > 1:
        jitter = statistics.mean(
            abs(latencies[i] - latencies[i - 1])
            for i in range(1, len(latencies))
        )
    else:
        jitter = 0

else:
    average_latency = 0
    jitter = 0

packet_loss = (
    (sent_packets - received_packets)
    / sent_packets
) * 100

# Display results
print("\nNetwork Report")
print("-------------")

print(f"Packets sent: {sent_packets}")
print(f"Packets received: {received_packets}")
print(f"Packet loss: {packet_loss:.2f}%")
print(f"Average latency: {average_latency:.2f} ms")
print(f"Jitter: {jitter:.2f} ms")

# Send report through TCP
report = (
    f"Packets={sent_packets}, "
    f"Received={received_packets}, "
    f"Loss={packet_loss:.2f}%, "
    f"Latency={average_latency:.2f}ms, "
    f"Jitter={jitter:.2f}ms"
)

tcp_client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

tcp_client.connect((TCP_HOST, TCP_PORT))

tcp_client.sendall(report.encode())

response = tcp_client.recv(1024)

print("\nTCP Server:", response.decode())

tcp_client.close()
