"""Feature schema only. No application/process monitoring is implemented."""
ALLOWED = {"unique_app_count", "app_switch_count", "active_duration_s"}
def validate(payload):
    return {k: payload[k] for k in ALLOWED if k in payload}
