import speech_recognition as sr
import streamlit as st

def get_voice_input():
    """
    Capture voice input and convert to text
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            st.write("🎤 Listening... Please speak your career goal")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
        text = recognizer.recognize_google(audio)
        return text
        
    except sr.UnknownValueError:
        st.error("Sorry, I could not understand the audio")
        return ""
    except sr.RequestError:
        st.error("Speech recognition service error")
        return ""
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return ""