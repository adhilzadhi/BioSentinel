def calculate_risk_score(genuine_probability):
    if not 0 <= genuine_probability <= 1:
        raise ValueError("Probability must be between 0 and 1.")
    return round(100 * (1 - genuine_probability), 2)
