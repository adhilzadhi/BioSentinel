# 🛡️ BioSentinel
**AI-Based Insider Threat Detection Using Multi-Modal Behavioral Biometrics**

![Status](https://img.shields.io/badge/status-In%20Development-orange)
![Frontend](https://img.shields.io/badge/frontend-HTML%2FCSS%2FJavaScript-orange)
![Backend](https://img.shields.io/badge/backend-Python%20Flask-blue)
![Database](https://img.shields.io/badge/database-SQLite-lightgrey)

> 🚧 **Work in progress:** This is an initial project scaffold. The dashboard and API starter are provided. System-wide behavioural collection, a trained Random Forest model, validated risk thresholds and automatic security enforcement are not implemented yet.

## Overview
BioSentinel aims to support continuous authentication and insider-threat detection by analysing:
- Keystroke dynamics
- Mouse/touchpad behaviour
- Application usage patterns

Behavioural features are intended to be analysed by a machine-learning model. A risk score can then support a decision to continue a session or request re-authentication.

## Project modules
1. **Account & Security** – account access and authentication.
2. **Behavioural Data Collection** – keyboard, mouse/touchpad and application activity metadata.
3. **Feature Extraction & Data Preparation** – conversion of collected metadata into numerical features.
4. **Detection, Monitoring & Response** – model-based analysis, risk scoring and security response.

## Repository structure
```text
BioSentinel/
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── collectors/
│   ├── services/
│   └── ml/
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── data/
├── models/
├── docs/
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Run locally
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python backend/app.py
```
Then open `frontend/index.html` in a browser. The dashboard uses sample status values until real collectors and a trained model are integrated.

## API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | API health check |
| GET | `/api/summary` | Event count summary |
| POST | `/api/events` | Store behavioural metadata |
| POST | `/api/analyse` | Model analysis when a trained model is available |

## Risk score
The planned formula is `Risk Score = 100 × (1 − genuine-user probability)`. This formula must use a meaningful probability from a validated model. A raw percentage of matching samples is not automatically a model probability.

## Privacy and safety
- Collect only necessary behavioural metadata with informed consent.
- Do not collect passwords, typed text, message contents or other sensitive input.
- Browser JavaScript cannot reliably monitor system-wide keyboard activity or other applications. Such functionality requires a separately designed, permission-based desktop agent.
- Do not use this development scaffold as a production security system.

## Development roadmap
- [x] Initial repository structure
- [x] HTML/CSS/JavaScript dashboard scaffold
- [x] Flask API starter and SQLite event storage
- [x] Feature schema and risk-score helper
- [ ] Consent-based desktop data collector
- [ ] Prepare labelled behavioural dataset
- [ ] Train and evaluate Random Forest model
- [ ] Calibrate probabilities and risk thresholds
- [ ] Integrate authentication and response workflow
- [ ] Security, privacy and usability testing

## Team
Add team members, guide and institution details here.

**BioSentinel – Continuous Behavioural Security for a Safer Digital Environment.**
