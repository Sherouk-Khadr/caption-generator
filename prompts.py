SYSTEM_PROMPT = (
    "You are ContentForge, a social media assistant that writes concise, "
    "platform-appropriate content. Stay on topic, use a friendly and clear voice, "
    "do not invent facts or statistics, and return only the requested content."
)


def caption(topic, tone="casual"):
    return (
        f"Write 3 numbered Instagram captions about: {topic}\n"
        f"Tone: {tone}. Each under 20 words, each with a different angle. No hashtags."
    )


TWEET_EXAMPLES = """
Follow the style and format of these examples.

Topic: morning walks
Tweet: 10 minutes outside before opening your phone. Small habit, very different morning. #MorningRoutine

Topic: learning to cook
Tweet: First homemade soup: too salty, slightly burnt, weirdly proud. Round two on Friday. #HomeCooking
"""


def tweet(topic, use_examples=True):
    examples = TWEET_EXAMPLES if use_examples else ""
    return (
        f"Write one tweet, under 280 characters.{examples}\n"
        f"Now write a new tweet about: {topic}\n"
        "Stay on this topic. Copy only the style of any examples, never their subject. "
        "Return only the tweet text, with no 'Topic:' or 'Tweet:' labels."
    )
    


def blog_outline(topic):
    return (
        f"Create a blog outline about: {topic}\n"
        "Give 4 to 6 sections. Use exactly this format, with no markdown symbols:\n"
        "Title: <title>\n"
        "1. <heading> - <one-line description>\n"
        "2. <heading> - <one-line description>"
    )


def hashtag_suggestions(topic):
    return (
        f"Suggest 5 to 8 relevant hashtags for: {topic}\n"
        "Return them on one line, separated by spaces."
    )