from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def generate_description(name, category, features):
    prompt = f"""
    Write a short, SEO-friendly description for:
      Product: {name}
      Category: {category}
      Features: {', '.join(features)}
      Max 100 words, friendly tone.
      """
    response = client.chat.completions.create(model=settings.MODEL_NAME,
                                              messages=[{"role": "user", "content": prompt}])
    return response.choices[0].message.content.strip()
