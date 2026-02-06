from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: API Key not found.")
else:
    client = genai.Client(api_key=api_key)
    print("SEARCHING FOR AVAILABLE MODELS...\n")
    
    # This lists all models your API key can access
    for model in client.models.list():
        # We only want to see "generateContent" models (the ones for chat)
        if "generateContent" in model.supported_actions:
            print(f"- {model.name}")