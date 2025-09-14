import os
from dotenv import load_dotenv
import google.generativeai as genai
from google.generativeai import list_models

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

models = list_models()
print([m.name for m in models])