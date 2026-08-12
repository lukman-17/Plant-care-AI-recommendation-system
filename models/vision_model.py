import json
from PIL import Image

from google.genai import types
from models.gemini_client import client


def identify_plant(image: Image.Image):
    """
    Identify a plant from an uploaded image using Gemini Vision.
    """

    prompt = """
You are an expert botanist.

Identify the plant in the uploaded image.

Return ONLY valid JSON.

{
    "plant_name": "",
    "scientific_name": "",
    "confidence": "",
    "description": ""
}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            image
        ],
        config=types.GenerateContentConfig(
            temperature=0.2
        )
    )

    text = response.text.strip()

    # Remove markdown if Gemini returns ```json
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)