import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat(history=[])

print("Gemini Terminal Chat — type 'quit' to exit\n")

while True:
    msg = input("You: ")

    if msg.lower() == "quit":
        break

    response = chat.send_message(msg)
    print("Gemini:", response.text, "\n")
