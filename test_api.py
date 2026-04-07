import os
from dotenv import load_dotenv
import google.genai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

# List available models
models = client.models.list()
for model in models:
    print(f"Available model: {model.name}")

# Try with first available model
if models:
    response = client.models.generate_content(
        model=models[0].name,
        contents="Hello, how are you?"
    )
    print(f"Response: {response.text}")