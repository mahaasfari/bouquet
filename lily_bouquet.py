"""
Voxel Lily Bouquet
Created by Lenda Almalki (ليندا المالكي)
Instagram: @LENDA_ALM   TikTok: @LOLIA_I
(c) 2026 Lenda Almalki. All rights reserved.

Streamlit page for the web (WebGL) version of the bouquet.
The bouquet itself lives in index.html and is drawn in the visitor's browser,
so the server needs no OpenGL, pygame or screen.

Run locally:  streamlit run lily_bouquet.py
"""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Voxel Lily Bouquet", page_icon="🌸", layout="wide")

# dark page, no extra padding around the 3D view
st.markdown(
    """
    <style>
      .stApp { background: #040405; }
      .block-container { padding: 0.5rem 0.5rem 0 0.5rem; max-width: 100%; }
      header[data-testid="stHeader"] { background: transparent; }
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")

if hasattr(st, "iframe"):                      # Streamlit 1.56+
    st.iframe(html, height=820)
else:                                          # older Streamlit
    import streamlit.components.v1 as components
    components.html(html, height=820)
