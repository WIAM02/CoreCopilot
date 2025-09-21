import streamlit as st
from Utils.api import upload_pdfs_api


def render_uploader():
    st.markdown("""
      <style>
      /* ===== Sidebar Global ===== */
      [data-testid="stSidebar"] {
          background: #f7f8fa; /* light gray background */
          padding: 20px 18px;
          border-right: 1px solid #e0e0e0;
      }

      /* Section Title */
      .sidebar-title {
          font-size: 15px;
          font-weight: 600;
          margin: 18px 0 12px 0;
          color: #333;
          text-transform: uppercase;
          letter-spacing: 0.5px;
      }

      /* New Chat button */
      .new-chat-btn {
          display: block;
          width: 100%;
          text-align: center;
          padding: 12px;
          margin-bottom: 16px;
          background: white;
          border: 1px solid #ddd;
          border-radius: 10px;
          font-size: 14px;
          font-weight: 500;
          cursor: pointer;
          transition: all 0.2s ease-in-out;
      }
      .new-chat-btn:hover {
          border-color: #0072ff;
          color: #0072ff;
      }

      /* Recent chats */
      .chat-history {
          display: flex;
          flex-direction: column;
          gap: 8px;
      }
      .chat-item {
          padding: 10px 14px;
          border-radius: 10px;
          background: white;
          font-size: 14px;
          color: #444;
          cursor: pointer;
          transition: all 0.2s ease-in-out;
          border: 1px solid #e0e0e0;
      }
      .chat-item:hover {
          background: #eef5ff;
          border: 1px solid #0072ff;
          color: #0072ff;
      }

      /* Upload box */
      .upload-box {
          background: white;
          padding: 14px;
          border-radius: 12px;
          border: 1px dashed #b3c7ff;
          font-size: 14px;
          text-align: center;
          margin-top: 6px;
      }

      /* Settings & Help */
      .side-btn {
          display: block;
          padding: 10px 14px;
          margin: 6px 0;
          background: white;
          border-radius: 8px;
          font-size: 14px;
          color: #444;
          text-align: left;
          cursor: pointer;
          border: 1px solid #e0e0e0;
          transition: 0.2s;
      }
      .side-btn:hover {
          background: #eef5ff;
          border: 1px solid #0072ff;
          color: #0072ff;
      }

      /* Upgrade to Pro */
      .upgrade-btn {
          background: linear-gradient(90deg, #00c6ff, #0072ff);
          color: white;
          text-align: center;
          padding: 14px;
          border-radius: 12px;
          font-weight: 600;
          font-size: 15px;
          box-shadow: 0 3px 10px rgba(0,0,0,0.1);
          cursor: pointer;
          transition: 0.2s;
      }
      .upgrade-btn:hover {
          opacity: 0.95;
      }
      </style>
    """, unsafe_allow_html=True)

    with st.sidebar:
        # New Chat
        st.markdown('<div class="upgrade-btn">➕ New Chat</div>', unsafe_allow_html=True)

        # Recent chats
        st.markdown('<div class="sidebar-title">🕑 Recent Chats</div>', unsafe_allow_html=True)
        history_items = ["About figma design", "Mobility assessment", "Hardware purchase"]
        st.markdown('<div class="chat-history">', unsafe_allow_html=True)
        for h in history_items:
            if st.button(h, key=f"history-{h}", use_container_width=True):
                st.session_state.messages = [{"role": "user", "content": f"Loaded history: {h}"}]
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # Upload PDFs
        st.markdown('<div class="sidebar-title">📂 Upload PDFs</div>', unsafe_allow_html=True)
        uploaded_files = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True, label_visibility="collapsed")
        if st.button("📤 Upload to DB") and uploaded_files:
            response = upload_pdfs_api(uploaded_files)
            if response.status_code == 200:
                st.success("✅ Files uploaded successfully!")
            else:
                st.error(f"❌ Error: {response.text}")

        st.markdown("<hr>", unsafe_allow_html=True)

        # Settings & Help
        st.markdown('<div class="sidebar-title">⚙️ Settings</div>', unsafe_allow_html=True)
        st.markdown('<div class="side-btn">⚙️ Open Settings</div>', unsafe_allow_html=True)

        st.markdown('<div class="sidebar-title">❓ Help</div>', unsafe_allow_html=True)
        st.markdown('<div class="side-btn">💡 Get Help</div>', unsafe_allow_html=True)

        