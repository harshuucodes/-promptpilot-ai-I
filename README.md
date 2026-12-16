# PromptPilot

PromptPilot is a simple AI-powered prompt enhancer built with Python, Streamlit, and Groq.

It takes a rough prompt and rewrites it to be clearer, more specific, and better structured while preserving the original intent.

## Features

- Improve the clarity and structure of rough prompts
- Keep enhancements balanced and concise
- Download the enhanced prompt as a text file
- Uses Groq's API with the `openai/gpt-oss-120b` model

## Tech stack

- Python
- Streamlit
- Groq API
- python-dotenv

## Run locally

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Install the dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Create a file named `.env` in the project folder.
5. Add your own Groq API key to that local file:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

   Keep `.env` private. It is excluded from GitHub by `.gitignore`.

6. Start the app:

   ```powershell
   py -m streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Create a new app and select this GitHub repository.
2. Set the main file path to `app.py`.
3. In the app's **Secrets** settings, add your key:

   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```

4. Deploy the app.

Never commit your real `.env` file, API key, or Streamlit secrets file to GitHub. Anyone using a public app can send requests through it, which may consume the API quota associated with the configured key.

## Project files

- `app.py` — Streamlit application
- `requirements.txt` — Python dependencies
- `.gitignore` — excludes local secrets and temporary files

## Model

The app currently requests `openai/gpt-oss-120b` through Groq. Model availability and account limits are controlled by Groq.
