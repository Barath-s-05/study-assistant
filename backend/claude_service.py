import os
import requests

API_KEY = os.environ.get("GROQ_API_KEY", "")

def generate_flashcards(text):
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {
                    "role": "user",
                    "content": f"Generate 3 flashcards from this text.\nFormat:\nQ: question\nA: answer\n\nText: {text}"
                }
            ]
        }
    )
    return r.json()["choices"][0]["message"]["content"]
