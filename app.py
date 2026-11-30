
import socket
import time
import statistics
import streamlit as st

from network_agent import network_agent


# ==========================================
# NetPilot AI - Network Monitoring Dashboard
# ==========================================

st.set_page_config(
    page_title="NetPilot AI",
    page_icon="🌐",
    layout="wide"
)

UDP_HOST = "127.0.0.1"
UDP_PORT = 5001

TCP_HOST = "127.0.0.1"
TCP_PORT = 5000


# ==========================================
# UDP Network Monitoring
# ==========================================

def run_monitor(simulate_loss=False):

    latencies = []
    sent = 0
    received = 0

    udp = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    udp.settimeout(0.5)

    for i in range(20):

        message = f"NetPilot Probe {i + 1}"

        sent += 1

        # Simulate packet loss for demonstration
        if simulate_loss and i % 4 == 0:
            time.sleep(0.05)
            continue

        start = time.perf_counter()

        udp.sendto(
            message.encode(),
            (UDP_HOST, UDP_PORT)
        )

        try:
            response, address = udp.recvfrom(1024)

            end = time.perf_counter()

            latency = (end - start) * 1000

            latencies.append(latency)
            received += 1

        except socket.timeout:
            pass

        time.sleep(0.05)

    udp.close()

    # Calculate average latency
    average_latency = (
        statistics.mean(latencies)
        if latencies else 0
    )

    # Calculate jitter
    if len(latencies) > 1:

        jitter = statistics.mean(
            abs(latencies[i] - latencies[i - 1])
            for i in range(1, len(latencies))
        )

    else:
        jitter = 0

    # Calculate packet loss
    packet_loss = (
        (sent - received) / sent
    ) * 100

    # ======================================
    # Send monitoring report through TCP
    # ======================================

    report = (
        f"Packets={sent}, "
        f"Received={received}, "
        f"Loss={packet_loss:.2f}%, "
        f"Latency={average_latency:.2f}ms, "
        f"Jitter={jitter:.2f}ms"
    )

    tcp = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    tcp.settimeout(3)

    try:

        tcp.connect((TCP_HOST, TCP_PORT))

        tcp.sendall(report.encode())

        response = tcp.recv(1024).decode()

    finally:
        tcp.close()

    return {
        "sent": sent,
        "received": received,
        "loss": packet_loss,
        "latency": average_latency,
        "jitter": jitter,
        "response": response,
        "latencies": latencies
    }


# ==========================================
# Dashboard Interface
# ==========================================

st.title("🌐 NetPilot AI")

st.subheader(
    "Intelligent Network Monitoring System"
)

st.write(
    "Monitor network latency, packet loss, "
    "jitter and connection performance."
)

st.caption(
    "TCP: Reliable report delivery | "
    "UDP: Network performance probes"
)

st.divider()


# ==========================================
# Monitoring Controls
# ==========================================

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "Run Network Test",
        type="primary",
        use_container_width=True
    ):

        with st.spinner("Monitoring network..."):

            try:

                result = run_monitor(
                    simulate_loss=False
                )

                st.session_state["result"] = result

                st.session_state.pop(
                    "agent_report",
                    None
                )

            except Exception as error:

                st.error(
                    f"Network error: {error}"
                )


with col2:

    if st.button(
        "Simulate Packet Loss",
        use_container_width=True
    ):

        with st.spinner("Running simulation..."):

            try:

                result = run_monitor(
                    simulate_loss=True
                )

                st.session_state["result"] = result

                st.session_state.pop(
                    "agent_report",
                    None
                )

            except Exception as error:

                st.error(
                    f"Network error: {error}"
                )


# ==========================================
# Display Network Results
# ==========================================

if "result" in st.session_state:

    result = st.session_state["result"]

    st.divider()

    st.subheader("Network Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average Latency",
        f"{result['latency']:.2f} ms"
    )

    col2.metric(
        "Packet Loss",
        f"{result['loss']:.2f}%"
    )

    col3.metric(
        "Jitter",
        f"{result['jitter']:.2f} ms"
    )

    col4.metric(
        "Packets Received",
        f"{result['received']}/{result['sent']}"
    )

    # ======================================
    # TCP Report
    # ======================================

    st.divider()

    st.subheader("TCP Server Report")

    st.success(result["response"])

    st.code(
        f"Packets sent: {result['sent']}\n"
        f"Packets received: {result['received']}\n"
        f"Packet loss: {result['loss']:.2f}%\n"
        f"Average latency: {result['latency']:.2f} ms\n"
        f"Jitter: {result['jitter']:.2f} ms"
    )

    # ======================================
    # Network Diagnostic Agent
    # ======================================

    st.divider()

    st.subheader("🤖 NetPilot Diagnostic Agent")

    st.write(
        "The diagnostic agent investigates "
        "network measurements using its tools."
    )

    if st.button(
        "Run AI Diagnosis",
        type="primary"
    ):

        with st.spinner(
            "Agent analyzing network..."
        ):

            metrics = {
                "loss": result["loss"],
                "latency": result["latency"],
                "jitter": result["jitter"]
            }

            report = network_agent(metrics)

            st.session_state["agent_report"] = report


    if "agent_report" in st.session_state:

        report = st.session_state["agent_report"]

        st.markdown("### Diagnostic Results")

        st.write(
            "**Packet Loss:**",
            report["packet_loss_analysis"]
        )

        st.write(
            "**Latency:**",
            report["latency_analysis"]
        )

        st.write(
            "**Jitter:**",
            report["jitter_analysis"]
        )

        st.divider()

        st.info(
            report["diagnosis"]
        )

else:

    st.info(
        "Click Run Network Test to begin monitoring."
    )
