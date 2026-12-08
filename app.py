import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="English to Hindi Translator",
    page_icon="🌐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Translation Function
def translate_text(text):
    try:
        url = "https://api.mymemory.translated.net/get"

        params = {
            "q": text,
            "langpair": "en|hi"
        }

        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        translated_text = data["responseData"]["translatedText"]

        if data["responseStatus"] == 200 and translated_text:
            return translated_text

        return None

    except requests.RequestException:
        return None
    except (KeyError, TypeError, ValueError):
        return None
        # Custom CSS
st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.main .block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(135deg, #142b59, #2563eb);
    padding: 40px 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 700;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.result {
    background: white;
    border: 1px solid #dbeafe;
    border-left: 5px solid #2563eb;
    border-radius: 14px;
    padding: 25px;
    margin-top: 20px;
}

.result-label {
    color: #64748b;
    font-size: 15px;
    font-weight: 600;
}

.hindi-text {
    color: #142b59;
    font-size: 30px;
    font-weight: 600;
    line-height: 1.8;
    font-family: "Noto Sans Devanagari", sans-serif;
    word-break: break-word;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# Website Header
st.markdown("""
<div class="hero">
    <h1>🌐 English to Hindi Translator</h1>
    <p>Translate English Words and Sentences into Hindi</p>
    <p>Intelligent Language Translation System</p>
</div>
""", unsafe_allow_html=True)
# Sample Sentences
samples = {
    "Hello": "Hello",
    "How are you?": "How are you?",
    "Good morning": "Good morning",
    "Thank you": "Thank you",
    "What is your name?": "What is your name?",
    "I am fine": "I am fine",
    "Good night": "Good night",
    "I love India": "I love India",
    "Please help me": "Please help me",
    "I am a student": "I am a student"
}

# Sample Selection
st.subheader("✨ Try Sample Sentences")

selected = st.selectbox(
    "Choose an example",
    ["Select a sample"] + list(samples.keys()),
    key="sample_choice",
    on_change=lambda: st.session_state.update(
        sentence_input=st.session_state.sample_choice
        if st.session_state.sample_choice != "Select a sample"
        else ""
    )
)

# English Input
st.subheader("📝 English Text")

if "sentence_input" not in st.session_state:
    st.session_state.sentence_input = ""

sentence = st.text_area(
    "Enter your English word or sentence",
    key="sentence_input",
    placeholder="Type your English text here...",
    height=120
)

# Translation Button
translate_button = st.button(
    "🌐 Translate to Hindi",
    use_container_width=True
)
# Translation Process
if translate_button:

    if sentence.strip():

        with st.spinner("Translating your text..."):

            result = translate_text(sentence.strip())

        if result:

            st.markdown("""
            <div class="result">
                <p class="result-label">🇮🇳 Hindi Translation</p>
            """, unsafe_allow_html=True)

            st.markdown(
                f'<div class="hindi-text">{result}</div>',
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            st.success("Translation completed successfully!")

        else:
            st.error(
                "Translation failed. Please try again later."
            )

    else:
        st.warning("Please enter an English word or sentence.")


# Clear Button
if st.button("✖ Clear", use_container_width=True):
    st.session_state.sentence_input = ""
    st.session_state.sample_choice = "Select a sample"
    st.rerun()


# About Project
st.divider()

st.subheader("📚 About This Project")

col1, col2 = st.columns(2)

with col1:
    st.metric("Source Language", "English")

with col2:
    st.metric("Target Language", "Hindi")

st.info(
    "An English to Hindi language translation system "
    "designed to translate words and sentences."
)

# Footer
st.markdown("""
<div class="footer">
    English to Hindi Translation Project<br>
    Language Translation System
</div>
""", unsafe_allow_html=True)
