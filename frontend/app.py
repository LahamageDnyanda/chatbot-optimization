import streamlit as st
import requests
import os
from dotenv import load_dotenv
from datetime import datetime

# 🔹 Load environment variables
load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

# 🔹 Streamlit page setup
st.set_page_config(page_title="Customer Service Chatbot", page_icon="🛍️")
st.title("🛍️ Customer Service Chatbot")
st.markdown("Ask me about orders, refunds, or any general question!")

# 🔹 Initialize session variables
if "user_id" not in st.session_state:
    st.session_state.user_id = "atharva"  # you can set dynamic IDs later

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
                    ("Bot", """Hi there! 👋  
            I’m **Nova**, your Flipkart Customer Support Assistant. 💬  
            How can I help you today?"""
           )
    ]

# 🔹 Chat UI container
chat_container = st.container(height=500, border=True)

# Display existing chat history
for sender, msg in st.session_state.chat_history:
    if sender == "You":
        chat_container.chat_message("user", avatar="👤").write(msg)
    else:
        chat_container.chat_message("assistant", avatar="🛍️").write(msg)


# 🔹 Function: Send message to backend FastAPI
def get_response(message: str) -> str:
    """Send user query to FastAPI backend and return chatbot response."""
    try:
        payload = {"user_id": st.session_state.user_id, "message": message}
        res = requests.post(f"{API_URL}/chat", json=payload, timeout=30)
        res.raise_for_status()
        data = res.json()
        return data.get("reply", "Sorry, I didn’t understand that.")
    except requests.exceptions.RequestException as e:
        return f"⚠️ Connection error: {e}"
    except Exception as e:
        return f"⚠️ Unexpected error: {e}"


# 🔹 Handle user input
if user_input := st.chat_input("Type your query here..."):
    # Add user message to chat history
    st.session_state.chat_history.append(("You", user_input))
    chat_container.chat_message("user", avatar="👤").write(user_input)

    # Fetch bot response
    response = get_response(user_input)

    # Add bot message to history and display
    st.session_state.chat_history.append(("Bot", response))
    chat_container.chat_message("assistant", avatar="🛍️").write(response)


# 🔹 Function: Clear chat
def clear_chat():
    """Clear chat history in frontend (and optionally backend)."""
    st.session_state.chat_history = []
    # Optional: send a request to backend to clear user's chat history
    # try:
    #     requests.delete(f"{API_URL}/history/{st.session_state.user_id}")
    # except Exception:
    #     pass


st.button("Clear Chat", on_click=clear_chat)