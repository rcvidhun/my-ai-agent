import os
import time
from datetime import date
from google import genai
from google.genai import types

print("Searching for cybersecurity internships...")

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

prompt = f"""
Today is {date.today()}.

Find exactly 3 CURRENT cybersecurity internships
available to students in India.

Requirements:
- No application or registration fee.
- Suitable for beginner or college students.
- Include remote opportunities if available.

For each internship provide:
1. Company name
2. Internship role
3. Eligibility
4. Stipend, if mentioned
5. Application deadline
6. Direct application link
7. Evidence that there is no application fee

Important:
- Search the web for current opportunities.
- Prefer official company career pages.
- Do not invent companies, links, deadlines or fee details.
- If the fee cannot be verified, clearly say "Not verified".
- If fewer than 3 genuine opportunities are found, say so.
"""

for attempt in range(1, 4):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=[
                    types.Tool(
                        google_search=types.GoogleSearch()
                    )
                ]
            )
        )

        report = response.text

        print("\n===== 3 CYBERSECURITY INTERNSHIPS =====")
        print(report)

        with open("internships_report.md", "w", encoding="utf-8") as file:
            file.write(report)

        print("\nReport saved successfully!")
        break

    except Exception as error:
        if "503" not in str(error) or attempt == 3:
            raise

        wait_time = 20 * attempt
        print(f"Server busy. Retrying in {wait_time} seconds...")
        time.sleep(wait_time)
