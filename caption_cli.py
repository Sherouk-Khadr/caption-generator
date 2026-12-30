import os
import sys

import groq
from dotenv import load_dotenv

import prompts
from history import ContentHistory

MODEL = "openai/gpt-oss-120b"
TONES = ["casual", "funny", "professional"]
MENU = "\n1) Caption  2) Tweet  3) Blog outline  4) View history  5) Quit  r) Regenerate"


def ask(client, messages):
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0.8)
    return response.choices[0].message.content.strip().removeprefix("Tweet:").strip()


def start_messages(prompt):
    return [
        {"role": "system", "content": prompts.SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]


def build_request(choice):
    topic = input("Topic: ").strip()
    if not topic:
        print("Please type a topic first.")
        return None

    if choice == "1":
        tone = input(f"Tone ({', '.join(TONES)}) [casual]: ").strip().lower()
        if tone not in TONES:
            tone = "casual"
        return "caption", topic, prompts.caption(topic, tone)
    if choice == "2":
        return "tweet", topic, prompts.tweet(topic)
    return "blog outline", topic, prompts.blog_outline(topic)


def generate(client, content_type, topic, messages):
    output = ask(client, messages)
    if content_type == "caption":
        try:
            output += "\n\n" + ask(client, start_messages(prompts.hashtag_suggestions(topic)))
        except groq.APIError:
            print("(Couldn't get hashtags this time.)")
    return output


def main():
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        sys.exit("No API key found. Add GROQ_API_KEY to your .env file (see README).")

    client = groq.Groq(api_key=api_key)
    history = ContentHistory()
    history.load()
    last = None  # (type, topic, messages, output)
    print("Welcome to ContentForge!")

    try:
        while True:
            print(MENU)
            choice = input("Choose: ").strip().lower()

            if choice in ("5", "quit"):
                break
            if choice == "4":
                history.show()
                continue

            try:
                if choice in ("1", "2", "3"):
                    request = build_request(choice)
                    if request is None:
                        continue
                    content_type, topic, prompt = request
                    messages = start_messages(prompt)
                elif choice == "r":
                    if last is None:
                        print("Generate something first.")
                        continue
                    content_type, topic, messages, previous = last
                    change = input("Change [make it shorter]: ").strip() or "make it shorter"
                    messages = messages + [
                        {"role": "assistant", "content": previous},
                        {"role": "user", "content": f"Rewrite it: {change}. Keep the same format."},
                    ]
                else:
                    print("Please choose 1-5 or r.")
                    continue

                output = generate(client, content_type, topic, messages)
                print("\n" + output)
                history.add(content_type, topic, output)
                last = (content_type, topic, messages, output)
            except groq.AuthenticationError:
                print("Your API key was rejected. Check GROQ_API_KEY in .env and restart.")
            except groq.RateLimitError:
                print("Rate limit reached. Wait a minute and try again.")
            except groq.APIConnectionError:
                print("Can't reach Groq. Check your internet connection.")
            except groq.APIError as error:
                print(f"Groq returned an error: {error}")
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        history.save()

    print("History saved. Bye!")


if __name__ == "__main__":
    main()