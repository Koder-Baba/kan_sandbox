import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Kan Sandbox Game", layout="wide")

# Page ke margins kam karne ke liye taaki game full screen dikhe
st.markdown("""
    <style>
        .block-container { padding: 0rem; max-width: 100%; }
        header, footer { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

# index.html file ko read karke display karna
with open("index.html", "r", encoding="utf-8") as f:
    html_data = f.read()

components.html(html_data, height=800, scrolling=False)
