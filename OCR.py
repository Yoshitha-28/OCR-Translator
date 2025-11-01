# ============================================================
# 📄 Google Cloud Vision OCR (Document Text Detection)
# Streamlit app (no local key saving)
# ============================================================

import streamlit as st
from google.cloud import vision
import io
import os
import json

st.set_page_config(page_title="Google Cloud Vision OCR", page_icon="📄")

st.title("📄 Google Cloud Vision OCR (Document Text Detection)")
st.write("This app uses **Google Cloud Vision API** to extract text from documents or images. Upload your credentials JSON and an image file, then view the extracted text.")

# --- Upload credentials ---
st.subheader("🔐 Upload your Google Cloud credentials JSON")
cred_file = st.file_uploader("Google Key.json", type=["json"])

if cred_file:
    creds_data = json.load(cred_file)
    os.environ["GOOGLE_APPLICATION_CREDENTIALS_JSON"] = cred_file.name

    # Initialize Vision Client from JSON (in memory)
    client = vision.ImageAnnotatorClient.from_service_account_info(creds_data)
    st.success(f"✅ Credentials loaded successfully from {cred_file.name}")

    # --- Upload image ---
    st.subheader("📷 Upload an image file (JPG, PNG, JPEG)")
    image_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

    if image_file:
        # Read image bytes
        image_bytes = image_file.read()
        image = vision.Image(content=image_bytes)

        st.image(image_bytes, caption="Uploaded Image", use_container_width=True)

        # --- OCR extraction ---
        with st.spinner("🔍 Extracting text..."):
            response = client.document_text_detection(image=image)

        if response.error.message:
            st.error(f"❌ API Error: {response.error.message}")
        else:
            text = response.full_text_annotation.text
            if text.strip():
                st.subheader("📝 Extracted Text:")
                st.text_area("Extracted Text", text, height=300)
                st.download_button("💾 Download Text", data=text, file_name="extracted_text.txt")
            else:
                st.warning("⚠️ No text detected in this image.")
else:
    st.info("⬆️ Please upload your Google Cloud credentials JSON file to continue.")
