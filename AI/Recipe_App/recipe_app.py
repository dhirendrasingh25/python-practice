import os

import streamlit as st
from google import genai
from streamlit.runtime.secrets import StreamlitSecretNotFoundError


st.set_page_config(page_title="AI Recipe Generator", page_icon="🍳", layout="centered")
st.title("🍳 AI Recipe Generator")


def get_api_key() -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        return api_key

    try:
        return str(st.secrets["GEMINI_API_KEY"]).strip()
    except (KeyError, FileNotFoundError, StreamlitSecretNotFoundError):
        return ""


api_key = get_api_key()

if not api_key:
    st.warning("Add your Gemini API key as GEMINI_API_KEY in Replit Secrets.")
    api_key = st.text_input("Gemini API key", type="password")

ingredients_text = st.text_input(
    "Ingredients",
    placeholder="chicken, rice, broccoli",
)
cuisine = st.selectbox(
    "Cuisine",
    ["Italian", "Chinese", "Indian", "Mexican", "Japanese", "Thai", "Mediterranean", "Other"],
)
diet = st.selectbox(
    "Diet",
    ["None", "Vegetarian", "Vegan", "Keto", "Paleo", "Gluten-Free"],
)


def generate_recipe(ingredients: list[str], cuisine: str, diet: str) -> str:
    prompt = f"""
Generate a food recipe using these ingredients: {", ".join(ingredients)}.
The recipe should be no more than 200 words.
Cuisine: {cuisine}.
Diet: {diet}.
Include ingredients and numbered instructions.
"""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-helium",
        contents=prompt,
    )
    return response.text


if st.button("Generate Recipe", type="primary", disabled=not api_key):
    ingredients = [item.strip() for item in ingredients_text.split(",") if item.strip()]
    if not ingredients:
        st.error("Please enter at least one ingredient.")
    else:
        with st.spinner("Creating your recipe..."):
            try:
                recipe = generate_recipe(ingredients, cuisine, diet)
                st.subheader("Your Recipe")
                st.markdown(recipe)
            except Exception as exc:
                st.error(f"Unable to generate a recipe: {exc}")