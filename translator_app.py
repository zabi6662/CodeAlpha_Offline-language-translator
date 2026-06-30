import streamlit as st
import argostranslate.translate as at
import pyttsx3

def offline_translate(text, src, tgt):
    try:
        languages = at.get_installed_languages()
        src_lang = next(lang for lang in languages if lang.code == src)
        tgt_lang = next(lang for lang in languages if lang.code == tgt)
        return src_lang.get_translation(tgt_lang).translate(text)
    except Exception as e:
        return f"❌ Translation Error: {e}"

def speak_offline(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 160)
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)  # default voice
    engine.say(text)
    engine.runAndWait()


st.set_page_config(page_title="Offline Translator + Voice", layout="centered")

st.markdown("<h1 style='text-align:center; color:#1e90ff;'>🌐 Offline Translator + Voice</h1>", unsafe_allow_html=True)
st.markdown("---")

languages = {
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "Hindi": "hi",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Chinese": "zh",
}

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("Source Language", list(languages.keys()))
with col2:
    tgt_lang = st.selectbox("Target Language", list(languages.keys()), index=1)

text = st.text_area("Enter text:", height=280, placeholder="Type or paste your text here...")

col3, col4 = st.columns(2)
translate_btn = col3.button("🔁 Translate", use_container_width=True)
speak_btn = col4.button("🔊 Speak (Offline)", use_container_width=True)

# Translation
if translate_btn:
    if not text.strip():
        st.warning("⚠️ Enter some text.")
    else:
        translated = offline_translate(text, languages[src_lang], languages[tgt_lang])
        st.session_state["translated"] = translated
        st.success("✅ Translation Successful")
        st.text_area("Translated Text:", translated, height=200)

# Speak
if speak_btn:
    if "translated" not in st.session_state:
        st.warning("⚠️ Translate text first.")
    else:
        with st.spinner("🎙️ Speaking offline..."):
            speak_offline(st.session_state["translated"])
        st.success("🔊 Spoken Successfully (Offline)")

st.markdown("---")
st.markdown("<p style='text-align:center;'>NLP Project</p>", unsafe_allow_html=True)
# run: streamlit run translator_app.
#I'm Zohaib Asghar, a BS Artificial Intelligence student with a 3.47 CGPA, passionate about AI, Machine Learning, Python, Frontend Development, and building practical software projects. I'm currently looking for internship opportunities to enhance my skills and gain professional experience.