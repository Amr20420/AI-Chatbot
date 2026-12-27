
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

if not api_key and "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("Gemini API Key not found!")
    st.stop()

# -----------------------------
# 3. Custom CSS & Animations
# -----------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #0f172a,
        #111827,
        #172554
    );
    color: white;
}

/* Hide Streamlit Header */
header {
    visibility: hidden;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* Logo */
.logo {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    letter-spacing: 4px;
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
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 35px;
}

/* Welcome Card */
.welcome {
    background: linear-gradient(
        120deg,
        rgba(56,189,248,0.12),
        rgba(129,140,248,0.12)
    );
    border: 1px solid rgba(129,140,248,0.35);
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin-bottom: 25px;
    animation: fadeIn 1s ease;
}

.welcome h2 {
    color: #e0f2fe;
}

.welcome p {
    color: #cbd5e1;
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
    background: rgba(30, 41, 59, 0.75);
    border: 1px solid rgba(148,163,184,0.15);
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
    animation: fadeIn 0.5s ease;
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 15px #6366f1;
}

/* Chat Input */
[data-testid="stChatInput"] {
    border: 1px solid #475569;
    border-radius: 15px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0b1120;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 50px;
    padding: 15px;
}

/* Status */
.status {
    text-align: center;
    color: #4ade80;
    font-size: 13px;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# 4. Sidebar
# -----------------------------

with st.sidebar:

    st.markdown("## 🤖 AMR AI")

    st.markdown("---")

    st.markdown("### 👨‍💻 Developer")

    st.markdown("**Amr Mahmoud**")

    st.write("Mechatronics Engineer")

    st.write("AI & Machine Learning Developer")

    st.markdown("---")

    st.markdown("### 🚀 Technologies")

    st.write("🐍 Python")
    st.write("⚡ Streamlit")
    st.write("🧠 Google Gemini API")

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.caption("Developed by Amr Mahmoud")

# -----------------------------
# 5. Main Header
# -----------------------------

st.markdown(
    '<div class="logo">AMR MAHMOUD</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Chatbot | Powered by Google Gemini</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="status">● Gemini AI Assistant</div>',
    unsafe_allow_html=True
)

# -----------------------------
# 6. Welcome Section
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <h2>👋 Welcome to Amr AI</h2>
        <p>
            Your intelligent AI assistant is ready.
            Ask questions, explore ideas, and learn something new!
        </p>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# 7. Display Chat History
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# -----------------------------
# 8. User Input
# -----------------------------

question = st.chat_input("💬 Ask Amr AI anything...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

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

        # Generate Gemini Response

        with st.spinner("✨ Amr AI is thinking..."):

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history
            )

        answer = response.text or "No response received."

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    except Exception as error:

        st.error(f"Gemini Error: {error}")

    finally:

        client.close()

# -----------------------------
# 9. Footer
# -----------------------------

st.markdown("""
<div class="footer">
    © 2026 AMR MAHMOUD |
    AI & Machine Learning Developer
    <br>
    Built with Python, Streamlit & Gemini AI
</div>
""", unsafe_allow_html=True)
