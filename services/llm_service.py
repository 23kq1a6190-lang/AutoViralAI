import os
from dotenv import load_dotenv

load_dotenv()

def generate_text(prompt: str, fallback: str) -> str:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        return fallback
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            messages=[
                {"role": "system", "content": "You are a careful social media content assistant. Do not fabricate live data or results."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=900
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        return fallback + f"\n\n[Demo fallback used because the AI request failed: {type(exc).__name__}. Check your API key and model name.]"
