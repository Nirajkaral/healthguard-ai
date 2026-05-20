import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

genai.configure(api_key=API_KEY)

def ask_ai(prompt):

    model = genai.GenerativeModel("gemini-1.5-pro")

    response = model.generate_content(prompt)

    return response.text
    