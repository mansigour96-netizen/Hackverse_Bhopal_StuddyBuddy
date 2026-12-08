# Backend: Call Gemini API

from google import genai

client = genai.Client()

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        return response.text
    except Exception:
        return None