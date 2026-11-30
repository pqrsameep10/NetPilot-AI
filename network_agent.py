
# NetPilot AI - Network Diagnostic Agent

def check_packet_loss(loss):
    if loss > 5:
        return "High packet loss detected"
    elif loss > 0:
        return "Some packet loss detected"
    else:
        return "No packet loss detected"


def check_latency(latency):
    if latency > 100:
        return "High latency detected"
    elif latency > 50:
        return "Moderate latency detected"
    else:
        return "Latency is normal"


def check_jitter(jitter):
    if jitter > 30:
        return "High jitter detected"
    else:
        return "Jitter is normal"


def network_agent(metrics):

    print("NetPilot Diagnostic Agent Started")

    # Agent observes network metrics
    loss = metrics["loss"]
    latency = metrics["latency"]
    jitter = metrics["jitter"]

    # Agent selects and calls diagnostic tools
    loss_result = check_packet_loss(loss)
    latency_result = check_latency(latency)
    jitter_result = check_jitter(jitter)

    # Agent analyzes tool results
    problems = []

    if loss > 5:
        problems.append("packet loss")

    if latency > 100:
        problems.append("high latency")

    if jitter > 30:
        problems.append("high jitter")

    # Generate diagnosis
    if problems:
        diagnosis = (
            "Network problems detected: "
            + ", ".join(problems)
        )
    else:
        diagnosis = (
            "Network performance appears stable."
        )

    # Generate report
    report = {
        "packet_loss_analysis": loss_result,
        "latency_analysis": latency_result,
        "jitter_analysis": jitter_result,
        "diagnosis": diagnosis
    }

    return report
