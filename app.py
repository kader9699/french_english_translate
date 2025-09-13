import streamlit as st
import openai
from gtts import gTTS
from io import BytesIO

st.title("✍️ Français → Anglais + Voix")

# Clé OpenAI
openai.api_key = st.secrets["OPENAI_API_KEY"]

# Champ texte pour écrire en français
french_text = st.text_area("Écris ton texte en français :", height=150)

if st.button("Traduire"):
    if french_text.strip() == "":
        st.warning("Merci d'écrire un texte !")
    else:
        translation = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Translate this French text to English:\n{french_text}"}]
        )
        english_text = translation.choices[0].message.content
        st.subheader("Texte en anglais")
        st.write(english_text)

        tts = gTTS(english_text, lang="en")
        audio_buffer = BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        st.audio(audio_buffer, format="audio/mp3")
        st.success("✅ Traduction et voix générées (via gTTS) !")