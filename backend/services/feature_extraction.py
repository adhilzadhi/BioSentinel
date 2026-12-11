NUMERIC_FEATURES = (
    "key_count", "avg_dwell_ms", "avg_flight_ms", "backspace_count",
    "movement_distance_px", "avg_speed_px_s", "click_count", "scroll_count",
    "idle_ratio", "unique_app_count", "app_switch_count", "active_duration_s"
)
def extract_features(payload):
    return {k: float(payload[k]) for k in NUMERIC_FEATURES
            if isinstance(payload.get(k), (int, float))}
