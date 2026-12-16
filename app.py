import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="PromptPilot",
    page_icon="✦",
    layout="centered",
)

st.title("PromptPilot")
st.caption("Turn rough ideas into clear, effective prompts.")

st.write(
    "Describe what you want an AI to do. PromptPilot will refine your "
    "instructions while keeping your original intent."
)

user_prompt = st.text_area(
    "Your prompt",
    placeholder="Example: Explain photosynthesis to a school student.",
    height=180,
)

def get_api_key():
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key

    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None


if st.button("Enhance prompt", type="primary", use_container_width=True):
    if not user_prompt.strip():
        st.warning("Enter a prompt first.")
    else:
        api_key = get_api_key()

        if not api_key:
            st.error(
                "Groq API key not found. Add GROQ_API_KEY to your local "
                ".env file or your Streamlit app's Secrets settings."
            )
        else:
            try:
                client = Groq(api_key=api_key)

                with st.spinner("Improving your prompt..."):
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are PromptPilot, a prompt-enhancement "
                                    "assistant. Rewrite the user's prompt to "
                                    "make it clearer, more specific, and better "
                                    "structured while preserving the original "
                                    "intent. Use a balanced level of detail. "
                                    "Do not add unnecessary requirements, "
                                    "length, explanations, or headings. Return "
                                    "only the improved prompt."
                                ),
                            },
                            {
                                "role": "user",
                                "content": user_prompt,
                            },
                        ],
                        temperature=0.4,
                    )

                enhanced_prompt = response.choices[0].message.content.strip()

                st.subheader("Enhanced prompt")
                st.text_area(
                    "Your improved prompt",
                    value=enhanced_prompt,
                    height=220,
                )
                st.download_button(
                    "Download prompt",
                    data=enhanced_prompt,
                    file_name="enhanced_prompt.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

            except Exception as error:
                st.error(
                    "The request could not be completed. Check your API "
                    "connection and Groq settings, then try again."
                )
                st.caption(f"Technical detail: {error}")

st.divider()
st.caption("PromptPilot · Built with Streamlit and Groq")
