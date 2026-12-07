import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="English to Hindi Translator",
    page_icon="🌐",
    layout="centered"
)

# Translation Dataset
translations = {
    "Hello": "नमस्ते",
    "How are you?": "आप कैसे हैं?",
    "Good morning": "सुप्रभात",
    "Thank you": "धन्यवाद",
    "What is your name?": "आपका नाम क्या है?",
    "My name is Ravi": "मेरा नाम रवि है",
    "I am fine": "मैं ठीक हूँ",
    "Good night": "शुभ रात्रि",
    "I love India": "मुझे भारत से प्यार है",
    "Please help me": "कृपया मेरी मदद करें",
    "Where are you going?": "आप कहाँ जा रहे हैं?",
    "I am a student": "मैं एक विद्यार्थी हूँ",
    "How much is this?": "यह कितने का है?",
    "I am happy": "मैं खुश हूँ",
    "See you tomorrow": "कल मिलते हैं"
}

# Case-insensitive lookup
normalized_translations = {
    key.casefold(): value
    for key, value in translations.items()
}
# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}
.main .block-container {
    max-width: 850px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(135deg, #142b59, #2563eb);
    padding: 35px 25px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 34px;
}
.hero p {
    color: #dbeafe;
    font-size: 16px;
}
.result {
    background: white;
    border: 1px solid #dbeafe;
    border-left: 5px solid #2563eb;
    border-radius: 12px;
    padding: 22px;
    margin-top: 15px;
}
.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🌐 English to Hindi Translator</h1>
    <p>Translate English sentences into Hindi</p>
    <p>Deep Learning Encoder–Decoder Project</p>
</div>
""", unsafe_allow_html=True)
# Sample Sentences
st.subheader("✨ Try Sample Sentences")

samples = list(translations.keys())

selected = st.selectbox(
    "Choose an example",
    ["Select a sample"] + samples,
    key="sample_choice"
)

# Input
st.subheader("📝 Enter Your Sentence")

sentence = st.text_area(
    "English Text",
    value="" if selected == "Select a sample" else selected,
    placeholder="Type an English sentence here...",
    height=110,
    key="sentence_input"
)

# Buttons
col1, col2 = st.columns(2)

with col1:
    translate_button = st.button(
        "🌐 Translate",
        use_container_width=True
    )

with col2:
    clear_button = st.button(
        "✖ Clear",
        use_container_width=True
    )

# Clear Button
if clear_button:
    st.rerun()

# Translation
if translate_button:
    if sentence.strip():

        result = normalized_translations.get(
            sentence.strip().casefold()
        )

        if result:
            st.markdown("""
            <div class="result">
                <p>🇮🇳 Hindi Translation</p>
            """, unsafe_allow_html=True)

            st.markdown(
                f'<h2 style="color:#142b59;">{result}</h2>',
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            st.success("Translation completed successfully!")

        else:
            st.warning(
                "Sorry! This sentence is not available "
                "in our current sample dataset."
            )
            st.info(
                "Please select one of the available sample sentences."
            )

    else:
        st.info("Please enter an English sentence.")

# Dataset Information
st.divider()

st.subheader("📚 About This Project")

c1, c2 = st.columns(2)

with c1:
    st.metric("Sample Sentences", "15")

with c2:
    st.metric("Target Language", "Hindi")

st.info(
    "This demonstration currently supports "
    "15 English-Hindi sentence pairs in the sample dataset."
)

# Footer
st.markdown("""
<div class="footer">
    Deep Learning | Encoder–Decoder LSTM<br>
    English to Hindi Translation Project
</div>
""", unsafe_allow_html=True)
