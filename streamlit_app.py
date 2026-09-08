import streamlit as st
import random

st.title("🎯 AI Career Path Advisor")

st.write("Get a personalized roadmap for your dream career 🚀")
st.info("✨ AI-powered personalized career guidance in seconds")

interest = st.text_input("Your Interests")
current_class = st.selectbox("Current Class", ["8", "9", "10", "11", "12"])
strengths = st.text_input("Your Strengths")
dream = st.text_input("Your Dream Career")

if st.button("Generate Roadmap"):
    st.subheader("📍 Your Career Roadmap")

    # Simulate AI tone variation
    tones = [
        "friendly mentor",
        "career advisor",
        "professional guide"
    ]
    tone = random.choice(tones)

    roadmap_intro = f"As a {tone}, based on your interest in {interest} and goal of becoming a {dream}, here’s a personalized roadmap for you:" 

    subjects = f"Focus on strengthening your {strengths} along with core subjects related to {interest}."

    exams = "Look into Olympiads, competitive exams, and skill-based competitions relevant to your field."

    colleges = f"Aim for top institutes offering strong programs in {dream}, such as IITs, NITs, or reputed private universities."

    backup = f"If the primary path doesn’t work out, explore related careers connected to {interest} like analyst, consultant, or researcher roles."

    # Add dynamic suggestions
    extra_tip = random.choice([
        "Start building small real-world projects early.",
        "Connect with mentors or seniors in this field.",
        "Stay consistent and track your progress monthly."
    ])

    st.markdown(f"""
    ### 🤖 AI Insight
    {roadmap_intro}

    ---

    ## 🚀 Step-by-Step Roadmap
    - Start early by exploring {interest} through projects, YouTube, and online platforms
    - Build consistency in studies from Class {current_class}
    - Develop practical exposure alongside academics

    ## 📚 Subjects to Focus
    - {subjects}

    ## 🏆 Exams & Competitions
    - {exams}

    ## 🎓 Colleges to Aim For
    - {colleges}

    ## 🔁 Backup Plan
    - {backup}

    ## 💡 Pro Tip
    - {extra_tip}

    ---
    💡 *Generated instantly using AI-driven logic for fast career clarity*
    """)
