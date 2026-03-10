import streamlit as st
import google.generativeai as genai

# ---------- CONFIGURE API KEY ----------
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# ---------- LOAD MODEL ----------
model = genai.GenerativeModel("models/gemini-flash-latest")


# ---------- MAIN FUNCTION ----------
def generate_explanation(topic, level):
    """
    Generates AI explanation for given topic and level
    """

    if not topic:
        return "⚠️ Please enter a topic."

    prompt = f"""
    You are an expert AI tutor.

    Explain the topic: {topic}
    Difficulty level: {level}

    Provide:
    - Simple explanation
    - Key points
    - Real-world example
    - Short summary

    Make it clear and student-friendly.
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Error generating response: {str(e)}"