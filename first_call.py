from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env into the environment
client = OpenAI()  # finds OPENAI_API_KEY by itself

resp = client.chat.completions.create(
    model="gpt-6-luna",
    messages=[{"role": "user",
               "content": "Write a two lines welcome for Nool."}],
)
print(resp.choices[0].message.content)
print(resp)  # second run: show the whole response object
# temp ?? --> low (value --> 0 , ), high( more creative )