"""Run one topic through every template, and the tweet with and without examples."""
import os

import groq
from dotenv import load_dotenv

import prompts
from caption_cli import ask, start_messages

load_dotenv()
client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))
topic = input("Topic: ").strip() or "studying for exams"

tests = {
    "Caption": prompts.caption(topic),
    "Blog outline": prompts.blog_outline(topic),
}
for i in (1, 2, 3):
    tests[f"Tweet WITHOUT examples #{i}"] = prompts.tweet(topic, use_examples=False)
    tests[f"Tweet WITH examples #{i}"] = prompts.tweet(topic)

for name, prompt in tests.items():
    print(f"\n=== {name} ===")
    try:
        print(ask(client, start_messages(prompt)))
    except groq.APIError as error:
        print(f"Request failed: {error}")