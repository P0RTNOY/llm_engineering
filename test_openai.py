import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()

try:
    image_response = client.images.generate(
        model="dall-e-3",
        prompt="A cute cat",
        size="1024x1024",
        n=1
    )
    print("Success without response_format!")
    print(image_response.data[0].url)
except Exception as e:
    print("Error:", e)
