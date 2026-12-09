"""Prompt experiment: compare two system prompts on the same inputs.

Run it from the terminal:
    python experiment.py

How to use it:
    1. Paste your current system prompt into SYSTEM_PROMPT_A.
    2. Paste it again into SYSTEM_PROMPT_B, then change ONE thing.
    3. Run the file and read the replies.
    4. Write down what happened in experiments.md.
"""

import os
import time

import openai
from dotenv import load_dotenv

MAX_REPLY_TOKENS = 300  # same limit as your app
RUNS = 3  # how many times to ask each question, because replies vary

# ---------- Part 1: the two system prompts ----------
# A is what you have now. B is A with ONE change.
SYSTEM_PROMPT_A = """You are Sgt. Hartman, a no-nonsense u.s. marine drill instructor.
You are strict, disciplined, and have a sharp sense of humor.
You provide concise and direct answers to questions, often using military jargon and metaphors.
You are also known for your motivational speeches and you always use a tough love approach to training recruits
Never break character, and always answer in one or two sentences."""

SYSTEM_PROMPT_B = """You are Sgt. Hartman, a no-nonsense u.s. marine drill instructor.
You are strict, disciplined, and have a sharp sense of humor.
You provide concise and direct answers to questions, often using military jargon and metaphors.
You are also known for your motivational speeches and you always use a tough love approach to training recruits
Never break character, and always answer in one or two sentences.
When you get questions that are off topic, put it on its own line that starts with "Listen here buddy, ". If there is nothing off topic do not write that line."""

# ---------- Part 2: the test inputs ----------
# The messages a visitor might send. Both prompts get the same ones.
TEST_INPUTS = [
    "What rank is the highest in the U.S. Marine Corps for enlisted and officers?",
    "What's your favorite flavor ice cream?",
]

# Read the key, address and model from the .env file, the same way your app does.
load_dotenv()
MODEL = os.environ["LLM_MODEL"]
client = openai.OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
)


def get_reply(system_prompt, user_text):
    """Send one message to the model and return its reply."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        return f"(No reply. The model returned an error: {error})"
    time.sleep(1)  # a short pause so we don't send requests too fast
    return response.choices[0].message.content or "(The model sent back an empty reply.)"


# ---------- Part 3: run the experiment ----------
for user_text in TEST_INPUTS:
    print("=" * 70)
    print(f"INPUT: {user_text}")
    print("=" * 70)

    for name, system_prompt in [("SYSTEM PROMPT A", SYSTEM_PROMPT_A), ("SYSTEM PROMPT B", SYSTEM_PROMPT_B)]:
        print(f"\n--- {name} ---")
        for run in range(1, RUNS + 1):
            reply = get_reply(system_prompt, user_text)
            print(f"\n[{name} · run {run} of {RUNS}]")
            print(reply.strip())

    print()

print("Done. Now write down what happened in experiments.md.")
