import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit as st

# Load API key from secrets
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content("Hello Gemini! What can you do?")
print(response.text)
