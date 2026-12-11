"""Feature schema only. No system-wide mouse tracking is implemented."""
ALLOWED = {"movement_distance_px", "avg_speed_px_s", "click_count", "scroll_count", "idle_ratio"}
def validate(payload):
    return {k: payload[k] for k in ALLOWED if k in payload}
