import React, { useState } from "react";
import axios from "axios";
import "./Chat.css"; // We'll add CSS similar to your Streamlit style

def render_chat():
    # --- Custom CSS for modern bubbles ---
    st.markdown("""
        <style>
        .chat-container { margin: 10px 0; }
        .chat-bubble {
            padding: 12px 16px;
            border-radius: 18px;
            margin-bottom: 10px;
            max-width: 75%;
            line-height: 1.5;
            font-size: 15px;
        }
        .user-bubble {
            background: linear-gradient(135deg, #00c6ff, #0072ff);
            color: white;
            margin-left: auto;
            text-align: left;
        }
        .assistant-bubble {
            background: #f1f1f1;
            color: #222;
            margin-right: auto;
            text-align: left;
            border: 1px solid #ddd;
        }
        .source-box {
            background: #fafafa;
            border-left: 4px solid #0072ff;
            padding: 8px 12px;
            margin-top: 6px;
            font-size: 14px;
        }
        </style>
    """, unsafe_allow_html=True)

    # --- Header ---
    st.markdown("## 🤖 Chat with your assistant")
    st.caption("Ask me anything about your documents or tasks!")


    # --- Initialize session state ---
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # --- Render messages ---
    for msg in st.session_state.messages:
        role_class = "user-bubble" if msg["role"] == "user" else "assistant-bubble"
        st.markdown(f'<div class="chat-container"><div class="chat-bubble {role_class}">{msg["content"]}</div></div>', unsafe_allow_html=True)

    # --- Chat input ---
    if user_input := st.chat_input("💬 Type your question here..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.markdown(f'<div class="chat-container"><div class="chat-bubble user-bubble">{user_input}</div></div>', unsafe_allow_html=True)

        # Call backend
        response = ask_question(user_input)
        if response.status_code == 200:
            data = response.json()
            answer = data["response"]
            sources = data.get("sources", [])

            # Assistant message
            st.markdown(f'<div class="chat-container"><div class="chat-bubble assistant-bubble">{answer}</div></div>', unsafe_allow_html=True)
            st.session_state.messages.append({"role": "assistant", "content": answer})

            # Sources (if any)
            if sources:
                src_html = "".join([f"<li>{src}</li>" for src in sources])
                st.markdown(f'<div class="source-box"><b>📃 Sources:</b><ul>{src_html}</ul></div>', unsafe_allow_html=True)
                st.session_state.messages.append({"role": "assistant", "content": "📃 Sources: " + ", ".join(sources)})
        else:
            st.error(f"⚠️ Error: {response.text}")
            
            
