import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_copy(product_name, description, platform, tone):

    prompt = f"""
You are an expert marketing copywriter.

Generate marketing content based on the following details.

Product Name:
{product_name}

Product Description:
{description}

Platform:
{platform}

Tone:
{tone}

Requirements:

- Adapt writing style for the selected platform.
- Match the selected tone.
- Keep content engaging and professional.
- Include hashtags when appropriate.
- Return only the final marketing copy.
"""

    response = model.generate_content(prompt)

    return response.text