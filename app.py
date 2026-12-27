
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# -----------------------------
# 1. Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Amr AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# 2. Load API Key
# -----------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("Gemini API Key not found!")
    st.stop()

# -----------------------------
# 3. Custom CSS & Animations
# -----------------------------

st.markdown("""
<style>

/* Default Theme Variables */
:root {
    color-scheme: light dark;
}

/* Light Mode */
@media (prefers-color-scheme: light) {

    :root {
        --main-text: #000000;
        --secondary-text: #475569;
        --main-bg: #f1f5f9;
        --card-bg: rgba(255,255,255,0.85);
        --chat-bg: #ffffff;
        --input-bg: #ffffff;
        --border-color: #cbd5e1;
        --footer-color: #64748b;
    }

}

/* Dark Mode */
@media (prefers-color-scheme: dark) {

    :root {
        --main-text: #ffffff;
        --secondary-text: #cbd5e1;
        --main-bg: #0f172a;
        --card-bg: rgba(30,41,59,0.85);
        --chat-bg: #1e293b;
        --input-bg: #ffffff;
        --border-color: #475569;
        --footer-color: #94a3b8;
    }

}

/* Main Background */
.stApp {
    background: var(--main-bg);
    color: var(--main-text);
}

/* Hide Header */
header {
    visibility: hidden;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* General Text */
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: var(--main-text);
}

/* Logo */
.logo {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    letter-spacing: 5px;
    background: linear-gradient(
        90deg,
        #38bdf8,
        #818cf8,
        #c084fc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: glow 3s ease-in-out infinite alternate;
}

/* Logo Animation */
@keyframes glow {
    from {
        filter: drop-shadow(0 0 5px #38bdf8);
    }
    to {
        filter: drop-shadow(0 0 20px #818cf8);
    }
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: var(--secondary-text);
    font-size: 16px;
    margin-bottom: 30px;
}

/* Welcome Card */
.welcome {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin-bottom: 25px;
    animation: fadeIn 1s ease;
}

.welcome h2 {
    color: var(--main-text);
}

.welcome p {
    color: var(--secondary-text);
}

/* Fade Animation */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
    animation: fadeIn 0.5s ease;
}

/* Chat Message Text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: var(--main-text);
}

/* Chat Input Container */
[data-testid="stChatInput"] {
    background: var(--input-bg);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    transition: all 0.3s ease;
}

/* Chat Input Text */
[data-testid="stChatInput"] textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #2563eb !important;
    background-color: transparent !important;
    font-size: 16px !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
    -webkit-text-fill-color: #64748b !important;
    opacity: 1 !important;
}

/* Input Focus */
[data-testid="stChatInput"]:focus-within {
    border: 1px solid #818cf8;
    box-shadow: 0 0 15px rgba(129,140,248,0.25);
}

/* Chat Input Button */
[data-testid="stChatInput"] button {
    color: #2563eb !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--main-bg);
}

/* Sidebar Text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--main-text);
}

/* Buttons */
.stButton button {
    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );
    color: white;
    border: none;
    border-radius: 10px;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 15px #6366f1;
}

/* Footer */
.footer {
    text-align: center;
    color: var(--footer-color);
    font-size: 13px;
    margin-top: 50px;
    padding: 15px;
}

/* Status */
.status {
    text-align: center;
    color: #16a34a;
    font-size: 13px;
    margin-bottom: 20px;
}

@media (prefers-color-scheme: dark) {
    .status {
        color: #4ade80;
    }
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# 4. Main Header
# -----------------------------

st.markdown(
    '<div class="logo">AMR</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="status">● AI Assistant Online</div>',
    unsafe_allow_html=True
)

# -----------------------------
# 5. Initialize Messages
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome Section

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <h2>👋 Welcome to Amr AI Assistant</h2>
        <p>
            Your intelligent AI assistant is ready.
            Ask questions, explore ideas, and learn something new!
        </p>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# 6. Display Chat History
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# 7. User Input & Gemini Response
# -----------------------------

question = st.chat_input(
    "💬 Ask Amr AI Assistant anything..."
)

if question:

    # Save User Message

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    client = genai.Client(api_key=api_key)

    try:

        # Prepare Conversation History

        history = [
            {
                "role": "user" if msg["role"] == "user" else "model",
                "parts": [{"text": msg["content"]}]
            }
            for msg in st.session_state.messages
        ]

        # Generate Gemini Response

        with st.spinner("✨ Amr AI Assistant is thinking..."):

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history
            )

        answer = response.text or "No response received."

        # Save Assistant Response

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as error:

        st.error(f"Gemini Error: {error}")

    finally:

        client.close()

    st.rerun()

# -----------------------------
# 8. Footer
# -----------------------------

st.markdown("""
<div class="footer">
    © 2026 AMR AI Assistant
    Mechatronics Engineer | AI & Machine Learning Developer
    <br>
    Built with Python, Streamlit & Gemini AI
</div>
""", unsafe_allow_html=True)
