import os
import sys

import groq
from dotenv import load_dotenv

MODEL = "openai/gpt-oss-120b"
TONES = ["casual", "funny", "professional"]


def generate_caption(client, topic, tone="casual"):
    prompt = (
        f"Write 3 short, upbeat Instagram captions about {topic}. "
        f"Tone: {tone}. Make each one take a different angle. "
        "Return only the numbered captions."
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    return response.choices[0].message.content.strip()


def main():
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        sys.exit("No API key found. Add GROQ_API_KEY to your .env file (see README).")

    client = groq.Groq(api_key=api_key)
    print("Caption Generator. Type 'quit' to exit.")

    while True:
        try:
            topic = input("\nTopic: ").strip()
            if topic.lower() == "quit":
                break
            if not topic:
                print("Please type a topic first.")
                continue

            tone = input(f"Tone ({', '.join(TONES)}) [casual]: ").strip().lower() or "casual"
            if tone == "quit":
                break
            if tone not in TONES:
                print("Unknown tone, using casual.")
                tone = "casual"

            print("\n" + generate_caption(client, topic, tone))
        except (KeyboardInterrupt, EOFError):
            print()
            break
        except groq.AuthenticationError:
            print("Your API key was rejected. Check GROQ_API_KEY in .env and restart.")
        except groq.RateLimitError:
            print("Rate limit reached. Wait a minute and try again.")
        except groq.APIConnectionError:
            print("Can't reach Groq. Check your internet connection.")
        except groq.APIError as error:
            print(f"Groq returned an error: {error}")

    print("Bye!")


if __name__ == "__main__":
    main()