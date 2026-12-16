import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = "openai/gpt-oss-120b"

st.set_page_config(
    page_title="PromptPilot",
    page_icon="✦",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 820px;
            padding-top: 3rem;
            padding-bottom: 3rem;
        }
        h1 { letter-spacing: -1.5px; }
        .subtitle { color: #64748b; margin-top: -12px; }
        div.stButton > button[kind="primary"] {
            background: #2563eb;
            border: 1px solid #2563eb;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_api_key():
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key.strip().strip('"').strip("'")

    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None


def enhance_prompt(prompt: str, api_key: str) -> str:
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.4,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are PromptPilot, an expert prompt editor. Improve the "
                    "user's prompt while preserving its original intent. Make it "
                    "clearer, more specific, and better structured. Add only useful "
                    "context or output requirements that naturally follow from "
                    "the original request. Keep the result balanced in length. "
                    "Do not make it unnecessarily long, invent facts, or change "
                    "what the user is asking. Return only the improved prompt, "
                    "with no introduction or explanation."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()


st.title("✦ PromptPilot")
st.markdown(
    '<p class="subtitle">Turn rough ideas into clear, effective prompts.</p>',
    unsafe_allow_html=True,
)

if "enhanced_prompt" not in st.session_state:
    st.session_state.enhanced_prompt = ""

prompt = st.text_area(
    "Your prompt",
    placeholder="Paste or write your rough prompt here...",
    height=180,
)

left, right = st.columns([3, 1])
with left:
    enhance_clicked = st.button(
        "Enhance prompt",
        type="primary",
        use_container_width=True,
    )
with right:
    clear_clicked = st.button("Clear", use_container_width=True)

if clear_clicked:
    st.session_state.enhanced_prompt = ""
    st.rerun()

if enhance_clicked:
    if not prompt.strip():
        st.warning("Enter a prompt first.")
    else:
        api_key = get_api_key()
        if not api_key:
            st.error(
                "Groq API key not found. Add GROQ_API_KEY to your local .env "
                "file or your Streamlit app's Secrets settings."
            )
        else:
            try:
                with st.spinner("Improving your prompt..."):
                    st.session_state.enhanced_prompt = enhance_prompt(
                        prompt.strip(),
                        api_key,
                    )
            except Exception:
                st.error(
                    "The prompt could not be enhanced. Check your API key and "
                    "connection, then try again."
                )

if st.session_state.enhanced_prompt:
    st.divider()
    st.subheader("Enhanced prompt")
    st.text_area(
        "Your improved prompt",
        value=st.session_state.enhanced_prompt,
        height=220,
        label_visibility="collapsed",
    )
    st.download_button(
        "Download prompt",
        data=st.session_state.enhanced_prompt,
        file_name="enhanced_prompt.txt",
        mime="text/plain",
        use_container_width=True,
    )

st.divider()
st.caption("PromptPilot · Powered by Groq")
