from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
MODEL = "gpt-6-luna"
RATES = {"gpt-6-luna": (0.10, 0.50), "gpt-6.2-sol": (2.00, 10.00)}  # USD per 1M: in, out

resp = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user",
               "content": "Write a one-line welcome for Nool."}],
)
print(resp.choices[0].message.content)

u = resp.usage
print("in:", u.prompt_tokens, "out:", u.completion_tokens, "total:", u.total_tokens)
print("reasoning:", u.completion_tokens_details.reasoning_tokens)

rate_in, rate_out = RATES[MODEL]
cost = u.prompt_tokens / 1_000_000 * rate_in + u.completion_tokens / 1_000_000 * rate_out
print(f"cost: ${cost:.6f}")
print(f"Nool's month (9,000 calls like this): ${cost * 9000:.2f}")
