
import streamlit as st
import requests
import html
import json
from pathlib import Path

st.set_page_config(
    page_title="AI Translator",
    page_icon="🌍",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e1b4b, #312e81);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    color: #ffffff;
}

.subtitle {
    text-align: center;
    color: #c7d2fe;
    font-size: 18px;
    margin-bottom: 30px;
}

.translator-card {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.15);
}

.stTextArea textarea {
    background-color: #f8fafc;
    color: #111827;
    border-radius: 12px;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #f8fafc;
    border-radius: 10px;
}

.stButton button {
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">🌍 AI Translator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Break language barriers. Connect with the world.</div>',
    unsafe_allow_html=True
)

# Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh",
    "Arabic": "ar",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Korean": "ko",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu"
}

# Session state
if "translation_history" not in st.session_state:
    st.session_state.translation_history = []

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

# Main translator
st.markdown('<div class="translator-card">', unsafe_allow_html=True)

col1, col2, col3 = st.columns([5, 1, 5])

with col1:
    source = st.selectbox(
        "Translate from",
        list(languages.keys()),
        index=0
    )

with col2:
    st.write("")
    st.write("")
    if st.button("🔄", help="Swap languages"):
        st.session_state.swap = not st.session_state.get("swap", False)
        st.rerun()

with col3:
    target = st.selectbox(
        "Translate to",
        list(languages.keys()),
        index=1
    )

if st.session_state.get("swap", False):
    source, target = target, source

text = st.text_area(
    "Enter your text",
    value=st.session_state.input_text,
    height=180,
    max_chars=5000,
    placeholder="Type or paste text here...",
    key="translator_input"
)

st.caption(f"Characters: {len(text)} / 5000")

button_col1, button_col2 = st.columns([3, 1])

with button_col1:
    translate_button = st.button(
        "✨ Translate",
        type="primary",
        use_container_width=True
    )

with button_col2:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.input_text = ""
        st.session_state.translated_text = ""
        st.rerun()

if translate_button:
    if not text.strip():
        st.warning("Please enter some text.")
    elif source == target:
        st.warning("Choose different languages.")
    else:
        try:
            with st.spinner("Translating your text..."):
                response = requests.get(
                    "https://api.mymemory.translated.net/get",
                    params={
                        "q": text,
                        "langpair": f"{languages[source]}|{languages[target]}"
                    },
                    timeout=30
                )

                response.raise_for_status()
                data = response.json()

                if data.get("responseStatus") == 200:
                    result = html.unescape(
                        data["responseData"]["translatedText"]
                    )

                    st.session_state.translated_text = result

                    st.session_state.translation_history.insert(
                        0,
                        {
                            "source": source,
                            "target": target,
                            "original": text,
                            "translated": result
                        }
                    )

                    st.success("Translation completed!")
                else:
                    st.error("Translation service could not translate this text.")

        except requests.RequestException:
            st.error("Connection problem. Please check your internet.")

st.markdown('</div>', unsafe_allow_html=True)

# Translation result
if st.session_state.translated_text:
    st.markdown("### 📝 Translation Result")

    st.text_area(
        "Translated text",
        value=st.session_state.translated_text,
        height=150,
        key="result_box"
    )

    if st.button("📋 Copy translation"):
        st.code(st.session_state.translated_text)

# Translation history
if st.session_state.translation_history:
    st.markdown("---")
    st.markdown("### 🕘 Recent Translations")

    for i, item in enumerate(st.session_state.translation_history[:5]):
        with st.expander(
            f"{item['source']} → {item['target']}: {item['original'][:40]}"
        ):
            st.write("Original:")
            st.write(item["original"])

            st.write("Translated:")
            st.write(item["translated"])

# Footer
st.markdown("---")
st.markdown(
    "<center>Made with ❤️ using Python and Streamlit</center>",
    unsafe_allow_html=True
)
