# PromptPilot

PromptPilot is a simple AI-powered prompt enhancer built with Python, Streamlit, and Groq.

It takes a rough prompt and rewrites it to be clearer, more specific, and better structured while preserving the user's original intent.

## Features

- Improve clarity and structure of prompts
- Keep enhancements balanced and concise
- Download the enhanced prompt as a text file
- Uses Groq's API for prompt enhancement

## Tech stack

- Python
- Streamlit
- Groq API
- python-dotenv

## Run locally

1. Clone or download this repository.
2. Install the dependencies:

   ```bash
   py -m pip install -r requirements.txt
   ```

3. Create a file named `.env` in the project folder.
4. Add your own Groq API key to `.env`:

   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```

5. Start the app:

   ```bash
   py -m streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Create a new app and select this GitHub repository.
2. Set the main file path to `app.py`.
3. In the app's Secrets settings, add:

   ```toml
   GROQ_API_KEY = "your_actual_groq_api_key"
   ```

4. Deploy the app.

**Important:** Never commit your real `.env` file, API key, or Streamlit secrets file to GitHub. The `.gitignore` file in this repository excludes these files.

## Model

The app currently requests `openai/gpt-oss-120b` through Groq. Model availability and account limits are controlled by Groq.

## License

No license has been added yet. Unless a license is added, normal copyright applies and others do not automatically receive permission to reuse this code.
