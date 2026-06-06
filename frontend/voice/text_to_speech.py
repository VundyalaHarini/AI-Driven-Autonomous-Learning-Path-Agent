from gtts import gTTS
import os
import tempfile
import streamlit as st

def speak(text):
    """
    Convert text to speech using Google TTS
    """
    if not text:
        return
    
    try:
        # Create gTTS object
        tts = gTTS(text=text, lang='en', slow=False)
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
            temp_filename = tmp_file.name
            tts.save(temp_filename)
        
        # Play the audio file
        os.system(f"start {temp_filename}" if os.name == 'nt' else f"xdg-open {temp_filename}")
        
        st.success("🔊 Speaking now...")
        
    except Exception as e:
        st.error(f"TTS Error: {str(e)}")