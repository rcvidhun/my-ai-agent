import os
import time
from google import genai

print("My AI Agent is starting...")

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

prompt = """
You are my personal AI assistant.

Give me:
1. Five important cybersecurity learning tips.
2. Three useful tasks I can complete today.
3. One motivational message.

Use simple English.
"""

# Try up to 3 times if Google's server is busy
for attempt in range(1, 4):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        print("\n===== MY AI ASSISTANT =====")
        print(response.text)
        break

    except Exception as error:
        if "503" not in str(error):
            raise

        if attempt == 3:
            raise

        wait_time = 20 * attempt
        print(f"Google server is busy. Retrying in {wait_time} seconds...")
        time.sleep(wait_time)
