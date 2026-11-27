# Instructor solution for the in-class JSON exercise (slide 34).
# Runs the three customer messages and checks each result against Nool's orders.
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()
client = OpenAI()

ORDERS = {"NL-10482": {"item": "clay vase"}, "NL-10517": {"item": "Siwa rug"}}


class ReturnRequest(BaseModel):
    order_id: str | None  # None when the customer gave no order number
    reason: Literal["damaged", "wrong_item", "changed_mind", "other"]
    wants_refund: bool
    items: list[str]


with open("customer_messages.txt", encoding="utf-8") as f:
    messages = [line.split(") ", 1)[1].strip() for line in f if line.strip()]

for message in messages:
    resp = client.responses.parse(
        model="gpt-6-luna",
        input=[
            {"role": "system", "content": "Extract the return request and decide should it be returned or not"
             "If there is no order number, set order_id to null."},
            {"role": "user", "content": message},
        ],
        text_format=ReturnRequest,
    )
    req = resp.output_parsed
    print(req)
    if req.order_id is None:
        print("  -> ask the customer for the order number")
    elif req.order_id not in ORDERS:  # a rule only Nool's data knows
        print("  -> unknown order:", req.order_id)
