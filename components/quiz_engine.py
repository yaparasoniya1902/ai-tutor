import streamlit as st
import google.generativeai as genai
import json

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_quiz(topic, level="Beginner", num_questions=5):

    if not topic:
        return None

    prompt = f"""
Create 5 multiple choice questions on {topic} for {level} level.

Return ONLY JSON in this format:
[
  {{
    "question": "",
    "options": ["", "", "", ""],
    "answer": ""
  }}
]
Keep questions short.
"""
    try:
        response = model.generate_content(prompt)

        text = response.text.strip()

        # 🔹 extract JSON safely
        start = text.find("[")
        end = text.rfind("]") + 1
        json_text = text[start:end]

        quiz_data = json.loads(json_text)
        return quiz_data

    except Exception as e:
        st.error(f"Quiz generation failed: {e}")
        return None