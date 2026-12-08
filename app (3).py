"""Rigor: Oversight Assurance Platform, served through Streamlit.

The MVP is a single self-contained web app (rigor.html). This wrapper embeds it
unchanged, so the UI, theme, behaviour and in-browser cryptography (SHA-256 chain,
Ed25519 signatures, Bayesian scoring) are identical to the original.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Rigor | Oversight Assurance Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove Streamlit chrome so only the Rigor app shows, edge to edge.
st.markdown(
    """
    <style>
      #MainMenu, header[data-testid="stHeader"], footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"], [data-testid="stSidebar"],
      [data-testid="collapsedControl"] { display: none !important; visibility: hidden; }
      .stApp { background: #f3f5f9; }
      .block-container { padding: 0 !important; max-width: 100% !important; }
      iframe { border: 0 !important; display: block; }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_PATH = Path(__file__).parent / "rigor.html"


@st.cache_data(show_spinner=False)
def load_html() -> str:
    return HTML_PATH.read_text(encoding="utf-8")


# Height of the embedded app viewport. The app scrolls inside it, and its sidebar
# stays pinned, exactly like the standalone page.
components.html(load_html(), height=1000, scrolling=True)
