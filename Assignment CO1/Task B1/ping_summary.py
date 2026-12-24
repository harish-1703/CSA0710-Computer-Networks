"""Summarise ping samples and calculate packet loss."""
RTT_MS = [4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4]

def summarise(samples):
    # TODO 1: Count successful RTT samples, calculate packet-loss
    # percentage, and calculate average RTT of received samples.
    # Return (loss_percent, average_rtt).
    received = [s for s in samples if s is not None]
    loss = 100 * (len(samples) - len(received)) / len(samples) if samples else 0.0
    average = sum(received) / len(received) if received else 0.0
    return loss, average

loss, avg = summarise(RTT_MS)
print(f"packet loss {loss:.1f} %")
print(f"average RTT {avg:.2f} ms")
