import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import requests
from voice.speech_to_text import get_voice_input
from voice.text_to_speech import speak

# Page config
st.set_page_config(
    page_title="AI Learning Path Agent",
    page_icon="🎓",
    layout="wide"
)

# Initialize session state
if 'generated_path' not in st.session_state:
    st.session_state['generated_path'] = ""
if 'skill_gap' not in st.session_state:
    st.session_state['skill_gap'] = []

# Title
st.title("🎓 AI-Driven Autonomous Learning Path Agent")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📌 Available Careers")
    careers_list = [
        "AI Engineer", "Data Scientist", "Web Developer",
        "Mobile Developer", "Machine Learning Engineer", "DevOps Engineer"
    ]
    for career in careers_list:
        st.write(f"- {career}")

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Text Input")
    
    goal = st.selectbox(
        "Select Career Goal:",
        ["", "AI Engineer", "Data Scientist", "Web Developer", 
         "Mobile Developer", "Machine Learning Engineer", "DevOps Engineer"]
    )
    
    skills = st.text_input(
        "Enter Your Current Skills (comma separated):",
        placeholder="e.g., python, sql, statistics"
    )
    
    if st.button("🚀 Generate Learning Path", use_container_width=True):
        if goal and skills:
            with st.spinner("Generating your personalized learning path..."):
                try:
                    response = requests.post(
                        "http://127.0.0.1:8000/generate-learning-path",
                        params={"goal": goal, "skills": skills},
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.session_state['generated_path'] = result["learning_path"]
                        st.session_state['skill_gap'] = result["skill_gap"]
                        
                        st.success("✅ Learning Path Generated!")
                        
                        # Display skill gap
                        st.subheader("📊 Skill Gap Analysis")
                        if result["skill_gap"]:
                            for skill in result["skill_gap"]:
                                st.markdown(f"- 🔴 **{skill}**")
                        else:
                            st.success("🎉 You have all required skills!")
                        
                        # Display learning path
                        st.subheader("🗺️ Your Learning Path")
                        st.markdown(result["learning_path"])
                        
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please select goal and enter skills")

with col2:
    st.subheader("🎤 Voice Input")
    
    if st.button("🎙️ Start Voice Input", use_container_width=True):
        voice_goal = get_voice_input()
        if voice_goal:
            st.success(f"You said: {voice_goal}")
            st.info("Now select this goal from the dropdown and generate path")
    
    if st.session_state['generated_path']:
        if st.button("🔊 Listen to Learning Path", use_container_width=True):
            speak(st.session_state['generated_path'])

# Footer
st.markdown("---")
st.markdown("Powered by Gemini AI | Voice by Google TTS & Speech Recognition")