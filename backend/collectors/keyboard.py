"""Feature schema only. No keystroke capture is implemented."""
ALLOWED = {"key_count", "avg_dwell_ms", "avg_flight_ms", "backspace_count"}
def validate(payload):
    return {k: payload[k] for k in ALLOWED if k in payload}
