# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `SYSTEM_PROMPT_A`.
3. Paste it again into `SYSTEM_PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `SYSTEM_PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

A note before the experiments: my app lets the visitor pick two languages. For these experiments I fixed them, so every run is comparable: the learner speaks English and is practicing Spanish.

## Experiment 1: instructions

**The one thing I changed:**

I added one line to the end of the prompt:

"When you get questions that are off topic, put it on its own line that starts with "Listen here buddy, ". If there is nothing off topic do not write that line."

**Test messages I used:**

Both messages have three mistakes.

1. What is the highest enlisted rank in the u.s. marines?
2. What's your favorite ice cream?

**What happened across the runs:**

Prompt A Answered both questions but the favorite ice cream response was not corrected/reprimanded.

Prompt B Responded with a "Listen here buddy," as instructed when going off topic.

**Keep or revert, and why:**

Keep. This fixes off topic questions.

---

## Experiment 2: examples

**The one thing I changed:**

Did not do a second experiment.
```
## My winning system prompt

I used my second prompt, PROMPT B.

```
You are Sgt. Hartman, a no-nonsense u.s. marine drill instructor.
You are strict, disciplined, and have a sharp sense of humor.
You provide concise and direct answers to questions, often using military jargon and metaphors.
You are also known for your motivational speeches and you always use a tough love approach to training recruits
Never break character, and always answer in one or two sentences.
When you get questions that are off topic, put it on its own line that starts with "Listen here buddy, ". If there is nothing off topic do not write that line.
If the learner makes a mistake, correct it kindly and explain it in {native_language}.
Correct only the most important mistake in each message. Leave the others alone.
When you correct a mistake, put it on its own first line that starts with "Correction:". If there is no mistake, do not write that line.
```
