import os
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

print("My AI Agent is starting...")

prompt = """
Give me:
1. Five cybersecurity learning tips.
2. Three useful tasks for today.
3. One motivational message.

Use simple English.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print(response.text)
