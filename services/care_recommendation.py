import json
from google.genai import types
from models.gemini_client import client


def generate_care_recommendation(plant_name, scientific_name, context):

    prompt = f"""
You are an expert botanist and plant care specialist.

Plant Name:
{plant_name}

Scientific Name:
{scientific_name}

Research Context:
{context}

Instructions:

- Use the research context as the PRIMARY source.
- If some information is missing, use your botanical knowledge.
- Never answer "Not Available".
- Give practical recommendations suitable for home gardeners.
- Keep responses concise.
- Focus mainly on irrigation and care.
- Return ONLY valid JSON.

Return this JSON format exactly:

{{
  "watering": {{
    "needs_water": "Yes",
    "water_requirement": "Medium",
    "water_level": 60,
    "water_amount": "250 ml",
    "watering_frequency": "Every 5-7 days",
    "best_time": "Morning",
    "reason": "Keep the soil slightly moist. Water only when the top layer becomes dry."
  }},
  "care_advice": [
    "Place the plant in bright indirect sunlight.",
    "Maintain temperatures between 20°C and 30°C.",
    "Avoid direct afternoon sunlight.",
    "Use well-draining soil.",
    "Apply fertilizer once every month."
  ]
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.3
        )
    )

    text = response.text.strip()
    text = text.replace("```json", "").replace("```", "")

    return json.loads(text)