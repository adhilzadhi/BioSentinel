# System architecture (planned)
1. User login and session establishment.
2. Consent-based collection of non-content keyboard timing, mouse/touchpad metadata and application activity.
3. Feature extraction into numeric values.
4. Random Forest model predicts genuine-user probability after training.
5. Risk score: `100 × (1 − genuine_probability)`.
6. Decision layer continues a low-risk session or requests re-authentication according to thresholds validated on data.

## Current implementation status
This scaffold includes the frontend dashboard, Flask API starter, SQLite event storage, feature schemas and a risk-score helper. System-wide collection, trained inference and enforcement are not implemented.
