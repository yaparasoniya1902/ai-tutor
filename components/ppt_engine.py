import streamlit as st
import google.generativeai as genai
import json
import re

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
model = genai.GenerativeModel("models/gemini-flash-latest")


# ---------- JSON CLEANER ----------
def clean_json(text):
    """
    Extract and repair JSON array safely
    """

    if not text:
        return None

    # remove markdown blocks
    text = re.sub(r"```json|```", "", text).strip()

    # find JSON array
    match = re.search(r"\[.*", text, re.DOTALL)
    if not match:
        return None

    json_text = match.group(0)

    # Try closing brackets if truncated
    if json_text.count("[") > json_text.count("]"):
        json_text += "]"

    return json_text


# ---------- MAIN FUNCTION ----------
def generate_slides(topic, level, num_slides=5):

    if not topic:
        st.warning("Please enter a topic")
        return None

    prompt = f"""
    Create presentation slides.

    Topic: {topic}
    Level: {level}

    Generate EXACTLY {num_slides} slides.

    IMPORTANT:
    • Return ONLY JSON
    • No explanations
    • No markdown

    Format:
    [
      {{
        "title": "Slide title",
        "points": ["point1", "point2", "point3"]
      }}
    ]
    """

    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.1,
                "max_output_tokens": 400
            }
        )

        raw_text = response.text

        json_text = clean_json(raw_text)

        if not json_text:
            st.error("❌ Could not extract JSON")
            st.code(raw_text)
            return None

        try:
            slides = json.loads(json_text)
            return slides

        except json.JSONDecodeError:
            st.error("⚠️ JSON corrupted — retrying once...")

            # 🔁 RETRY ONCE
            response = model.generate_content(prompt)
            raw_text = response.text
            json_text = clean_json(raw_text)

            if not json_text:
                st.code(raw_text)
                return None

            slides = json.loads(json_text)
            return slides

    except Exception as e:
        st.error(f"Slides generation error: {e}")
        return None