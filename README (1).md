# Rigor: Oversight Assurance Platform

Proves that human review of AI-written code actually works: seeds a safe, unmergeable defect into a twin of an
AI-authored PR, scores whether the reviewer catches it (Bayesian credible intervals), and records everything in a
hash-chained, digitally signed audit ledger.

Built by Rabia Ikram and Maryam Ikram for the Invozone Developer Competition.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repository (`app.py`, `rigor.html`, `requirements.txt`, `.streamlit/config.toml`).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, choose the repository and branch, and set **Main file path** to `app.py`.
4. Click **Deploy**. You get a public `https://<name>.streamlit.app` link.

## Notes

- `app.py` embeds `rigor.html` unchanged, so the UI and behaviour are identical to the standalone page.
- The ledger, SHA-256 chain, Ed25519 signatures and Bayesian scoring run in the browser (Web Crypto API).
- The GitHub App adapter, the sandboxed exploit oracle and the 90-day history (seed 42) are simulated.
