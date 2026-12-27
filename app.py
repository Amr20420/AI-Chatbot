
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY not found in .env file")
    st.stop()

# Page Configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")

# Initialize messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
question = st.chat_input("Ask me anything...")

if question:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Create a new Gemini Client
    client = genai.Client(api_key=api_key)

    try:

        # Prepare conversation history
        history = [
            {
                "role": "user" if msg["role"] == "user" else "model",
                "parts": [{"text": msg["content"]}]
            }
            for msg in st.session_state.messages
        ]

        # Generate response
        with st.spinner("Gemini is thinking..."):

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history
            )

        answer = response.text or "No response received."

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as error:
        st.error(f"Gemini Error: {error}")

    finally:
        # Close Client after request
        client.close()

    # Refresh Streamlit
    st.rerun()
