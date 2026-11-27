import base64

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

with open("damaged_vase.jpg", "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

resp = client.responses.create(
    model="gpt-6-luna",
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text", "text": "Is the vase damaged? How?"},
            {"type": "input_image",
             "image_url": f"data:image/jpeg;base64,{b64}"},
        ],
    }],
)
print(resp.output_text)
print(resp.usage.input_tokens)  # the image counts as input
