import os
from dotenv import load_dotenv
from google import genai

print("CODE STARTED")

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Explain API in simple words"
)

print(response.text)