import io
import os
import json
import asyncio
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from PIL import Image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ordered fallback chain: if one model returns 503 or 429, try the next
FALLBACK_MODELS = [
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
    "gemini-3.1-flash-lite",
]

PROMPT = """
Analyze this image and identify the main object.
You must respond ONLY with a valid JSON object in this exact format:
{
  "name": "Object Name",
  "description": "Provide a thorough, rich, and detailed description covering its physical appearance, materials, colors, unique features, and contextual use.",
  "box": [ymin, xmin, ymax, xmax]
}
The 'box' values must be integers between 0 and 1000.
Do not include markdown tags. Only output raw JSON.
"""

@app.post("/api/identify")
async def identify_object(file: UploadFile = File(...)):
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        return {
            "name": "API Key Missing",
            "description": "Please configure GEMINI_API_KEY in your Vercel environment variables.",
            "box": [0, 0, 0, 0]
        }

    client = genai.Client(api_key=api_key)
    content = await file.read()
    image = Image.open(io.BytesIO(content))

    last_error = ""

    for model_name in FALLBACK_MODELS:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=[image, PROMPT]
            )
            raw_text = response.text.replace("```json", "").replace("```", "").strip()
            return json.loads(raw_text)

        except Exception as e:
            err_str = str(e)
            last_error = f"[{model_name}] {err_str}"
            # If overloaded (503) or rate-limited (429), pause briefly and try the next model
            if "503" in err_str or "UNAVAILABLE" in err_str or "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
                await asyncio.sleep(0.5)
                continue
            # For any non-transient error (e.g., bad API key), stop immediately
            break

    return {
        "name": "AI Processing Error",
        "description": f"All fallback models failed. Last error: {last_error}",
        "box": [0, 0, 0, 0]
    }