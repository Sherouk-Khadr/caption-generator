# Caption Generator
A terminal tool that writes 3 social media captions for a topic, using the Groq API.

## Setup
1. Get a free API key at https://console.groq.com/keys (the free tier is rate-limited).
2. Run `pip install groq python-dotenv`
3. Create a `.env` file containing `GROQ_API_KEY=your_key_here`

## Run
`python caption_cli.py`, then type a topic. Type `quit` to exit.