# nool-demos · W03 Gen-AI Tools for the Modern Developer

Demo and lab scripts for the session, in the same order as the slides and the session scenario. They use a shared OpenAI key to walk through a small support assistant for **Nool**, an online shop that sells handmade Egyptian crafts.

## Setup (once)

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env             # put the shared key in .env only
git check-ignore .env            # must print .env
```

`.env.example` expects `OPENAI_API_KEY` and `OPENAI_MODEL` (default `gpt-6-luna`). Dependencies are `openai`, `python-dotenv`, and `pydantic`.

## What each file does

| File | Slide | What it shows |
| --- | --- | --- |
| `first_call.py` | 18 · Demo 1 | First chat completion: a two-line welcome for Nool, then the full response object. |
| `cost.py` | 25 · Demo 2 | Reads token usage (including reasoning tokens) and estimates the cost of one call and of 9,000 similar calls. |
| `structured.py` | 32–33 · Demo 3 | Parses a return message into a `ReturnRequest` (order id, reason, refund) and checks the order against Nool's data. |
| `customer_messages.txt` | 34 · Exercise | Three customer messages for the exercise: Arabic, English, and a message with no order number. |
| `exercise_returns.py` | 34 · Exercise solution | Runs those three messages, extracts items as well, and flags a missing or unknown order id. |
| `vision.py` + `damaged_vase.jpg` | 37 · Demo 4 | Sends a photo of a broken vase and asks whether it is damaged, and how. Image tokens show up in input usage. |
| `lab.py` + `prices.json` | 42–45 · Lab | Nool Assistant v1: short replies in the customer's language, priced from `prices.json`, and appended to `usage_log.csv`. |

Run any script with `python first_call.py` (or the file you want).

## Before the session

- Run each script once on the shared key. Token counts and costs will differ a little from the slides; that is expected.
- Check the rates in `prices.json` and `cost.py` against the OpenAI pricing page on the day of the session. Rates are USD per 1 million tokens (input, output).
- `damaged_vase.jpg` is an illustration of a broken vase. You can replace it with a real photo of the same name.
