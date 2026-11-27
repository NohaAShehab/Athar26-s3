from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

load_dotenv()
client = OpenAI()

ORDERS = {"NL-10482": {"item": "clay vase", "status": "delivered"},
          "NL-10517": {"item": "Siwa rug", "status": "delivered"}}


class ReturnRequest(BaseModel):
    order_id: str
    reason: Literal["damaged", "wrong_item", "changed_mind", "other"]
    wants_refund: bool


# message = "The vase in order NL-10482 arrived broken. I want my money back."
message = "The vase in order NL-8744545 arrived broken. I want my money back."


resp = client.responses.parse(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "Extract the return request."},
        {"role": "user", "content": message},
    ],
    text_format=ReturnRequest,
)

if resp.status != "completed":  # cut off or failed
    raise RuntimeError(resp.incomplete_details)

try:
    req = ReturnRequest.model_validate_json(resp.output_text)
except ValidationError as err:
    print("Bad shape:", err)  # log it, retry or reject
else:
    print(req)
    print(req.order_id, req.reason, req.wants_refund)
    if req.order_id not in ORDERS:  # a rule only Nool's data knows
        print("Unknown order:", req.order_id)
    else:
        print("We will call you to send the refund")