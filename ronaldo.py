from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# Page settings: wide layout so the site uses the full browser width
st.set_page_config(page_title="Cristiano Ronaldo – Career Achievements", page_icon="⚽", layout="wide")

# Hide Streamlit's default padding, menu and footer so the site looks full-screen
st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header, footer, #MainMenu {visibility: hidden; height: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Load the website file that sits in the same folder as this script
html = (Path(__file__).parent / "ronaldo.html").read_text(encoding="utf-8")

# Render it. Increase height if the bottom of the page gets cut off.
components.html(html, height=4200, scrolling=True)
