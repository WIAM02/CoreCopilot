import streamlit as st
from Component.upload import render_uploader
from Component.chatUI import render_chat
from Component.history_download import render_history_download

# --- Page config ---
st.set_page_config(page_title="AI Portage Chatbot", layout="wide")
# st.title("📃 AI Portage Chatbot")

# --- Global CSS for styling ---
st.markdown("""
    <style>
    /* Sidebar */
    .css-1d391kg {background: #f9fafa;}
    .sidebar-title {font-size: 18px; font-weight: 600; margin-bottom: 10px;}
    .upgrade-btn {
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white; text-align: center;
        padding: 10px; border-radius: 8px; margin-top: 20px;
    }
    /* Chat bubbles */
    .chat-bubble {
        padding: 12px 18px; border-radius: 12px; margin: 5px 0;
        max-width: 75%; line-height: 1.5;
    }
    .user {background: #DCF8C6; margin-left: auto;}
    .assistant {background: #F1F0F0; margin-right: auto;}
    </style>
""", unsafe_allow_html=True)

# --- Main Sections ---
render_uploader()
render_chat()
render_history_download()
