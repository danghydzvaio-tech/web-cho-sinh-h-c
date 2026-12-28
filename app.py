from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).parent
HTML_FILE = BASE_DIR / "index.html"

st.set_page_config(
    page_title="Ôn tập Động cơ Xăng 1",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit shell is intentionally minimal: the original HTML app contains
# the full 400-question bank, quiz logic, styling, and client-side progress.
st.markdown(
    """
    <style>
      #MainMenu, footer, header {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {width: 100% !important; border: 0 !important;}
      [data-testid="stAppViewContainer"] {overflow-x: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

if not HTML_FILE.exists():
    st.error("Không tìm thấy index.html. Hãy giữ app.py và index.html cùng thư mục.")
    st.stop()

html = HTML_FILE.read_text(encoding="utf-8")
# The app is a self-contained HTML/JavaScript application. It runs in the
# browser, so the original quiz interactions remain client-side.
components.html(html, height=1100, scrolling=True)
