# app.py
import streamlit as st
import os
from backend.utils import read_pdf, read_docx, read_txt, save_text_to_file
from backend.translator import translate_text
import json

# Setup
st.set_page_config(page_title="AI Language Translator & Localizer", layout="wide")
st.title("🌍 AI-Powered Document Translation & Localization")

# Load supported languages
with open("config/languages.json", "r", encoding="utf-8") as f:
    languages_data = json.load(f)

supported_languages = languages_data["supported_languages"]

# File upload
st.subheader("📤 Upload Document")
uploaded_file = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])

# Language selection
col1, col2 = st.columns(2)
with col1:
    target_lang = st.selectbox("Target Language", list(supported_languages.keys()), format_func=lambda x: supported_languages[x])
with col2:
    region = st.text_input("Region Code (e.g., en-GB, pt-BR) - Optional", value="").strip() or None

# Translate button
if st.button("🚀 Translate"):
    if not uploaded_file:
        st.error("Please upload a document.")
    else:
        with st.spinner("Translating..."):

            # Read file based on type
            file_content = ""
            try:
                if uploaded_file.type == "application/pdf":
                    file_content = read_pdf(uploaded_file)
                elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                    file_content = read_docx(uploaded_file)
                elif uploaded_file.type == "text/plain":
                    file_content = read_txt(uploaded_file)
                else:
                    st.error("Unsupported file type.")
                    st.stop()

                # Truncate if too long (model has limit)
                if len(file_content) > 5000:
                    st.warning("Document is long. Only first 5000 chars will be translated for demo.")
                    file_content = file_content[:5000]

                # Translate
                translated_text = translate_text(file_content, target_lang=target_lang, region=region)

                # Display result
                st.subheader("✅ Translated Text")
                st.text_area("Translation", translated_text, height=300)

                # Save and offer download
                os.makedirs("output/translated", exist_ok=True)
                output_path = f"output/translated/{uploaded_file.name.split('.')[0]}_translated_{target_lang}.txt"
                save_text_to_file(translated_text, output_path)

                st.download_button(
                    label="💾 Download Translated Text",
                    data=translated_text,
                    file_name=f"translated_{target_lang}.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error processing file: {e}")