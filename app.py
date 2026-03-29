import os
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg-8.1-essentials_build\bin"

import streamlit as st
from record_audio import start_recording, stop_recording
from asr_whisper import speech_to_text
from translate_text import translate_text
from tts import text_to_speech

st.set_page_config(page_title="Speech Translator")

st.title("Real-Time Speech Translator")

# LANGUAGES
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Turkish": "tr",
    "Dutch": "nl",
    "Swedish": "sv",
    "Polish": "pl",
    "Indonesian": "id",
    "Thai": "th",
    "Vietnamese": "vi"
}

lang_name = st.selectbox("Select Target Language", list(languages.keys()))
lang = languages[lang_name]

# session
if "stream" not in st.session_state:
    st.session_state.stream = None

if "audio_path" not in st.session_state:
    st.session_state.audio_path = None

# Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Start Recording"):
        st.session_state.stream = start_recording()
        st.success("Recording... 🎙️")

with col2:
    if st.button("⏹ Stop Recording"):
        if st.session_state.stream:
            st.session_state.audio_path = stop_recording(st.session_state.stream)
            st.success("Stopped! ✅")

            # PLAY RECORDED AUDIO
            st.subheader("Your Recorded Audio")
            st.audio(st.session_state.audio_path)

# Upload
uploaded_file = st.file_uploader("Upload Audio", type=["wav"])

if uploaded_file:
    st.subheader("Uploaded Audio Preview")
    st.audio(uploaded_file)

st.divider()

# Translate
if st.button("Translate"):

    try:
        if uploaded_file:
            with open("input.wav", "wb") as f:
                f.write(uploaded_file.read())
            audio_path = "input.wav"
        else:
            audio_path = st.session_state.audio_path

        if not audio_path:
            st.warning("Please record or upload audio")
            st.stop()

        # Speech → Text
        text = speech_to_text(audio_path)

        # Translate
        translated = translate_text(text, lang)

        # Text → Speech
        audio = text_to_speech(translated, lang)

        st.divider()

        st.subheader("Recognized Text")
        st.success(text)

        st.subheader("Translated Text")
        st.info(translated)

        st.subheader("Output Audio")
        st.audio(audio)

    except Exception as e:
        st.error(str(e))