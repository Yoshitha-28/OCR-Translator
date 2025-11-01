# ============================================================
# 🌐 Google Cloud Translation (v3)
# Streamlit app (no local key saving)
# ============================================================

import streamlit as st
from google.cloud import translate_v3 as translate
import json

st.set_page_config(page_title="Google Cloud Translator", page_icon="🌐")

st.title("🌐 Google Cloud Translator (Indian Languages)")
st.write("Translate text using **Google Cloud Translation API v3**. Upload your credentials JSON and enter text to translate.")

# --- Upload credentials ---
st.subheader("🔐 Upload your Google Cloud credentials JSON")
cred_file = st.file_uploader("Google Key.json", type=["json"])

if cred_file:
    creds_data = json.load(cred_file)
    client = translate.TranslationServiceClient.from_service_account_info(creds_data)
    st.success(f"✅ Credentials loaded successfully from {cred_file.name}")

    project_id = creds_data.get("project_id", "")
    parent = f"projects/{project_id}/locations/global"

    # --- Translation section ---
    st.subheader("📝 Enter text to translate")
    text_input = st.text_area("Input Text", height=200, placeholder="Type or paste text here...")
    target_language = st.selectbox("🌏 Target Language", ["en", "hi", "te", "ta", "bn", "ml", "mr"])

    if st.button("🚀 Translate"):
        if text_input.strip():
            with st.spinner("🔄 Translating..."):
                response = client.translate_text(
                    parent=parent,
                    contents=[text_input],
                    target_language_code=target_language,
                    mime_type="text/plain",
                )
                translation = response.translations[0].translated_text
            st.subheader("✅ Translated Text:")
            st.text_area("Output", translation, height=200)
            st.download_button("💾 Download Translation", data=translation, file_name="translated_text.txt")
        else:
            st.warning("⚠️ Please enter some text to translate.")
else:
    st.info("⬆️ Please upload your Google Cloud credentials JSON file to continue.")
