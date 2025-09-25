import streamlit as st
from openai import AzureOpenAI
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_ENDPOINT,
    AZURE_API_VERSION,
    AZURE_DEPLOYMENT_NAME,
)

# Initialize Azure client
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_API_VERSION,
    azure_endpoint=AZURE_ENDPOINT
)

st.title("🌸 AI Poem Generator")
st.write("Enter a theme, and I’ll generate a short poem for you!")

theme = st.text_input("Enter a theme (e.g., friendship, nature, space)")

if st.button("Generate Poem"):
    if theme.strip() != "":
        response = client.chat.completions.create(
            model=AZURE_DEPLOYMENT_NAME,  # use your deployment name
            messages=[
                {"role": "system", "content": "You are a creative poet."},
                {"role": "user", "content": f"Write a short 4-line poem about {theme}."}
            ],
            temperature=0.8
        )
        poem = response.choices[0].message.content
        st.success(poem)
    else:
        st.warning("Please enter a theme before generating.")
