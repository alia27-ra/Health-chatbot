import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-large"
HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def get_health_response(user_input):
    if not HF_API_KEY:
        raise ValueError("API key not found. Please check your .env file.")

    prompt = f"Answer this medical question clearly and safely: {user_input}"

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 200,
            "temperature": 0.7
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise Exception(f"Request failed: {response.status_code}, {response.text}")

    result = response.json()

    try:
        return result[0]["generated_text"]
    except Exception as e:
        return "❌ Error: Unexpected model response format."
