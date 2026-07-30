import streamlit as st
import ollama
import json
import re


MODEL_NAME = "qwen2.5:1.5b"


def chat(prompt):

    try:

        response = ollama.chat(

            model=MODEL_NAME,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        )

        return response["message"]["content"]

    except Exception as e:

        return f"Error: {e}"


def extract_json(text):

    text = text.strip()

    text = text.replace("```json", "")

    text = text.replace("```", "")

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:

        return match.group()

    return None


@st.cache_data(show_spinner=False)
def get_hotels_and_attractions(destination):

    prompt = f"""
You are an expert travel guide for Pakistan.

Destination:
{destination}

Return ONLY valid JSON.

Use this exact format:

{{
    "hotels":
    [
        {{
            "name":"",
            "description":"",
            "price":""
        }}
    ],

    "attractions":
    [
        {{
            "name":"",
            "description":"",
            "best_time":""
        }}
    ]
}}

Rules:

1. Give exactly 5 hotels.

2. Give exactly 5 tourist attractions.

3. Hotels and attractions MUST belong to {destination}.

4. Provide estimated hotel prices in PKR.

5. Best time should be a month or season.

6. Return ONLY JSON.

7. Do not include markdown.

8. Do not include explanations.

9. Do not write anything before or after the JSON.
"""

    response = chat(prompt)

    json_text = extract_json(response)

    if json_text is None:

        return None

    try:

        return json.loads(json_text)

    except json.JSONDecodeError:

        return None