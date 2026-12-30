# ContentForge

A terminal content generator using the Groq API: captions (with hashtags), tweets and blog outlines.

## Setup
1. Get a free API key at https://console.groq.com/keys
2. Run `pip install groq python-dotenv`
3. Create a `.env` file containing `GROQ_API_KEY=your_key_here`

## Run
- `python caption_cli.py`: menu with history and regenerate. History is saved to `history.json` on exit.
- `python compare.py`: compares the content types, and tweets with and without few-shot examples.