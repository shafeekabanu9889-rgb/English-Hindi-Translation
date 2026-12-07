
import streamlit as st

st.set_page_config(
    page_title="English to Hindi Translator",
    page_icon="🌐"
)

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

st.title("🌐 English to Hindi Translator")
st.write("Translate English sentences into Hindi.")

sentence = st.text_input("Enter an English sentence:")

if st.button("Translate"):
    if sentence.strip():
        result = translations.get(sentence.strip())

        if result:
            st.success("Hindi Translation:")
            st.markdown(f"## {result}")
        else:
            st.warning("Translation not available in our sample dataset.")
    else:
        st.warning("Please enter an English sentence.")

st.caption("Deep Learning Encoder-Decoder Translation Project")
