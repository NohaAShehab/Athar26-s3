import os, csv, json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()  # reads OPENAI_API_KEY
MODEL = os.environ["OPENAI_MODEL"]
PRICES = json.load(open("prices.json"))  # USD per 1M tokens

SYSTEM = ("You are Nool's support assistant. Nool sells handmade "
          "Egyptian crafts online. Shipping: 2-4 days in Egypt. "
          "Returns: within 14 days. Reply in the customer's "
          "language, politely, in under 80 words.")
TEMPLATE = "A customer asks: {question}"


def ask(question):
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": TEMPLATE.format(question=question)},
    ]
    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_completion_tokens=1000,  # includes hidden reasoning
    )
    return resp.choices[0].message.content, resp.usage


def cost_usd(usage):
    rate = PRICES[MODEL]
    return (usage.prompt_tokens / 1_000_000 * rate["input"]
            + usage.completion_tokens / 1_000_000 * rate["output"])


def log_call(question, usage, cost, path="usage_log.csv"):
    new_file = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["question", "model", "in", "out", "usd"])
        w.writerow([question, MODEL, usage.prompt_tokens,
                    usage.completion_tokens, f"{cost:.6f}"])


total = 0.0
for question in ["Do you ship to Alexandria?", "Is the Siwa rug handmade?",
                 "How do I return a gift?"]:
    answer, usage = ask(question)
    cost = cost_usd(usage)
    log_call(question, usage, cost)
    total += cost
    print(f"{question:<28} in={usage.prompt_tokens:>4} "
          f"out={usage.completion_tokens:>4} ${cost:.6f}")
print(f"Total: ${total:.6f}")
