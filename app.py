import os
AZURE_AI_ENDPOINT = os.getenv("AZURE_AI_ENDPOINT")
AZURE_AI_KEY = os.getenv("AZURE_AI_KEY")

if not AZURE_AI_ENDPOINT or not AZURE_AI_KEY:
    raise RuntimeError("Set AZURE_AI_ENDPOINT and AZURE_AI_KEY in your environment (see .env.example).")

# ...rest of your app code that uses AZURE_AI_ENDPOINT / AZURE_AI_KEY...
