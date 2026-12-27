
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini Client
client = genai.Client(api_key=api_key)

try:
    # Create Chat Session
    chat = client.chats.create(
        model="gemini-3.5-flash-lite"
    )

    print("AI Chatbot is Ready!")
    print("Type 'exit' to stop the chatbot.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            response = chat.send_message(question)

            print("AI:", response.text)

        except Exception as error:
            print("Error:", error)

finally:
    # Close Client when finished
    client.close()
