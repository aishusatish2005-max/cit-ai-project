# from transformers import pipeline
# generator = pipeline('text-generation', model='gpt2')
# output = generator("tell me a song name", max_length=40)
# print(output[0]['generated_text'])

import requests
import os
API_KEY = os.getenv("OPENAI_API_KEY")
response = requests.post(https://api-inference.huggingface.co/models/gpt2, headers={"Authorization": f"Bearer {API_KEY}"},json={"inputs": "python is a programming language"})
print(response.json())