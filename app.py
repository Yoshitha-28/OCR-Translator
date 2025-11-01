# ================================================================
# Google Cloud OCR + Translator (Vision + Translation v3)
#    — Modern UI with Groq Llama-3.1-8b-instant (Auto-Fix/QA)
# ================================================================

import streamlit as st
from google.cloud import vision, translate
from google.oauth2 import service_account
from PIL import Image
import io, json, requests
from typing import Optional, Tuple

# ================================================================
# Streamlit Configuration
# ================================================================
st.set_page_config(page_title="Google OCR + Translator + Groq", layout="wide")

# ================================================================
# Modern UI Styling (shadcn/ui + v0 inspired)
# ================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;
    --popover: 0 0% 100%;
    --popover-foreground: 222.2 84% 4.9%;
    --primary: 221.2 83.2% 53.3%;
    --primary-foreground: 210 40% 98%;
    --secondary: 210 40% 96.1%;
    --secondary-foreground: 222.2 47.4% 11.2%;
    --muted: 210 40% 96.1%;
    --muted-foreground: 215.4 16.3% 46.9%;
    --accent: 210 40% 96.1%;
    --accent-foreground: 222.2 47.4% 11.2%;
    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    --ring: 221.2 83.2% 53.3%;
}

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.stApp {
    background: hsl(var(--background));
    color: hsl(var(--foreground));
}

.main .block-container {
    max-width: 1400px;
    padding: 3rem 2rem;
    animation: fadeIn 0.4s ease-out;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Typography */
h1 {
    font-size: 2.5rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
    color: hsl(var(--foreground)) !important;
    margin-bottom: 0.5rem !important;
    line-height: 1.2 !important;
}

h2 {
    font-size: 1.5rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
    color: hsl(var(--foreground)) !important;
    margin-top: 2rem !important;
    margin-bottom: 1rem !important;
}

h3 {
    font-size: 1.25rem !important;
    font-weight: 600 !important;
    color: hsl(var(--foreground)) !important;
    margin-bottom: 0.75rem !important;
}

h4 {
    font-size: 1rem !important;
    font-weight: 500 !important;
    color: hsl(var(--muted-foreground)) !important;
}

.stCaption {
    color: hsl(var(--muted-foreground)) !important;
    font-size: 0.95rem !important;
    font-weight: 400 !important;
    margin-bottom: 2rem !important;
}

p, label, .stMarkdown {
    color: hsl(var(--foreground));
    line-height: 1.6;
}

/* Buttons */
div.stButton > button {
    background: hsl(var(--primary));
    color: hsl(var(--primary-foreground));
    border: none;
    border-radius: 0.5rem;
    font-weight: 500;
    padding: 0.625rem 1.25rem;
    font-size: 0.875rem;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    transition: all 0.15s ease;
}

div.stButton > button:hover {
    background: hsl(221.2 83.2% 48%);
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    transform: translateY(-1px);
}

div.stButton > button:active {
    transform: translateY(0);
}

/* Input Fields */
.stTextArea textarea, .stTextInput input {
    background: hsl(var(--background));
    border: 1px solid hsl(var(--input));
    border-radius: 0.5rem;
    color: hsl(var(--foreground));
    font-size: 0.875rem;
    padding: 0.625rem 0.75rem;
    line-height: 1.5;
}

.stTextArea textarea:focus, .stTextInput input:focus {
    outline: none;
    border-color: hsl(var(--ring));
    box-shadow: 0 0 0 3px hsla(var(--ring), 0.1);
}

.stTextArea textarea::placeholder, .stTextInput input::placeholder {
    color: hsl(var(--muted-foreground));
}

/* Select boxes */
div[data-baseweb="select"] > div {
    background: hsl(var(--background));
    border: 1px solid hsl(var(--input));
    border-radius: 0.5rem;
    font-size: 0.875rem;
}

div[data-baseweb="select"] > div:focus-within {
    border-color: hsl(var(--ring));
    box-shadow: 0 0 0 3px hsla(var(--ring), 0.1);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    border-bottom: 1px solid hsl(var(--border));
    padding-bottom: 0;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: hsl(var(--muted-foreground));
    border-radius: 0.5rem 0.5rem 0 0;
    padding: 0.625rem 1rem;
    font-weight: 500;
    font-size: 0.875rem;
    border: none;
    border-bottom: 2px solid transparent;
}

.stTabs [data-baseweb="tab"]:hover {
    color: hsl(var(--foreground));
    background: hsl(var(--accent));
}

.stTabs [aria-selected="true"] {
    color: hsl(var(--foreground));
    border-bottom-color: hsl(var(--primary));
    background: transparent;
}

/* File Uploader */
.stFileUploader > div {
    background: hsl(var(--background));
    border: 2px dashed hsl(var(--border));
    border-radius: 0.75rem;
    padding: 1.5rem;
    transition: all 0.2s ease;
}

.stFileUploader > div:hover {
    border-color: hsl(var(--primary));
    background: hsl(var(--accent));
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: hsl(var(--card));
    border-right: 1px solid hsl(var(--border));
    padding: 1.5rem 1rem;
}

section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: hsl(var(--foreground));
}

section[data-testid="stSidebar"] .stRadio > label,
section[data-testid="stSidebar"] .stSlider > label {
    color: hsl(var(--foreground));
    font-weight: 500;
    font-size: 0.875rem;
}

/* Radio buttons */
.stRadio [role="radiogroup"] label {
    background: hsl(var(--background));
    border: 1px solid hsl(var(--border));
    border-radius: 0.5rem;
    padding: 0.625rem 1rem;
    margin-bottom: 0.5rem;
    font-size: 0.875rem;
}

.stRadio [role="radiogroup"] label:hover {
    background: hsl(var(--accent));
    border-color: hsl(var(--primary));
}

/* Slider */
.stSlider > div > div > div > div {
    background: hsl(var(--primary));
}

.stSlider > div > div > div {
    background: hsl(var(--secondary));
}

/* Success/Error/Warning messages */
.stSuccess {
    background: hsl(142.1 76.2% 96.1%);
    border: 1px solid hsl(142.1 76.2% 86.1%);
    border-radius: 0.5rem;
    padding: 1rem;
    color: hsl(142.1 70.6% 45.3%);
}

.stError {
    background: hsl(0 85.7% 97.3%);
    border: 1px solid hsl(0 85.7% 87.3%);
    border-radius: 0.5rem;
    padding: 1rem;
    color: hsl(0 72.2% 50.6%);
}

.stWarning {
    background: hsl(47.9 95.8% 96.1%);
    border: 1px solid hsl(47.9 95.8% 86.1%);
    border-radius: 0.5rem;
    padding: 1rem;
    color: hsl(47.9 95.8% 53.1%);
}

/* Spinner */
.stSpinner > div {
    border-top-color: hsl(var(--primary)) !important;
    border-right-color: hsl(var(--primary)) !important;
}

/* Images */
img {
    border-radius: 0.75rem;
    border: 1px solid hsl(var(--border));
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06);
}

/* Horizontal rule */
hr {
    border: none;
    height: 1px;
    background: hsl(var(--border));
    margin: 2rem 0;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: hsl(var(--background));
}

::-webkit-scrollbar-thumb {
    background: hsl(var(--muted));
    border-radius: 5px;
    border: 2px solid hsl(var(--background));
}

::-webkit-scrollbar-thumb:hover {
    background: hsl(var(--muted-foreground));
}

/* Cards */
.card {
    background: hsl(var(--card));
    border: 1px solid hsl(var(--border));
    border-radius: 0.75rem;
    padding: 1.5rem;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06);
}

/* Hide Streamlit elements */
footer {visibility: hidden;}
#MainMenu {visibility: hidden;}
header {visibility: hidden;}

/* Column gaps */
[data-testid="column"] {
    padding: 0 0.5rem;
}

/* Smooth scroll */
html {
    scroll-behavior: smooth;
}
</style>
""", unsafe_allow_html=True)

# ================================================================
# Header
# ================================================================
st.title("OCR + Translator")
st.caption("Extract text from images and translate across multiple languages with AI-powered refinement")

# ================================================================
# Sidebar: Configuration
# ================================================================
with st.sidebar:
    st.header("Setup")

    cred_file = st.file_uploader("Upload Google Service Account JSON", type=["json"])
    credentials = None
    if cred_file:
        try:
            credentials = service_account.Credentials.from_service_account_info(json.load(cred_file))
            st.success("Google credentials loaded")
        except Exception as e:
            st.error(f"Failed to load: {e}")

    PROJECT_ID = st.text_input("GCP Project ID", placeholder="my-project-123")
    LOCATION = st.text_input("Translation Location", value="global")
    parent = f"projects/{PROJECT_ID}/locations/{LOCATION}" if PROJECT_ID else None

    st.markdown("---")
    st.subheader("Groq LLM")
    GROQ_API_KEY = st.text_input("Groq API Key", type="password", help="Used for Llama-3.1-8b-instant QA & correction")

    st.markdown("---")
    mode = st.radio("Choose Mode", ["Single Flow (OCR → Translate)", "Tabbed Mode"], index=0)
    ocr_area_height = st.slider("OCR box height", 150, 800, 300)
    translate_area_height = st.slider("Translation box height", 150, 800, 250)

# ================================================================
# Supported Languages
# ================================================================
SUPPORTED_LANGUAGES = {
    'auto': 'Auto-detect', 'en': 'English', 'hi': 'Hindi (हिन्दी)', 'te': 'Telugu (తెలుగు)',
    'ta': 'Tamil (தமிழ்)', 'bn': 'Bengali (বাংলা)', 'mr': 'Marathi (मराठी)',
    'gu': 'Gujarati (ગુજરાતી)', 'kn': 'Kannada (ಕನ್ನಡ)', 'ml': 'Malayalam (മലയാളം)',
    'pa': 'Punjabi (ਪੰਜਾਬੀ)', 'or': 'Odia (ଓଡ଼ିଆ)', 'fr': 'French (Français)',
    'es': 'Spanish (Español)', 'de': 'German (Deutsch)', 'it': 'Italian (Italiano)',
    'ru': 'Russian (Русский)', 'zh': 'Chinese (中文)', 'ja': 'Japanese (日本語)',
    'ko': 'Korean (한국어)', 'ar': 'Arabic (العربية)', 'pt': 'Portuguese (Português)',
    'id': 'Indonesian (Bahasa Indonesia)', 'th': 'Thai (ไทย)', 'ur': 'Urdu (اردو)',
    'ne': 'Nepali (नेपाली)', 'si': 'Sinhala (සිංහල)'
}

# ================================================================
# Groq LLM API Call
# ================================================================
import requests
import streamlit as st
from typing import Optional

def call_groq_llama(prompt: str, api_key: str, mode: str = "ocr") -> Optional[str]:
    """
    Sends text to Groq Llama-3.1-8B.
    mode = "ocr" → Fix & reorder OCR only (no translation)
    mode = "translate" → Polish translated text for fluency
    """
    if not api_key:
        st.warning("⚠️ Groq API key missing. Please enter it to continue.")
        return None

    if mode == "ocr":
        enhanced_prompt = f"""
You are an expert OCR text reconstruction system.

Your task:
1️⃣ The text below comes from an OCR engine that extracted chunks out of order.
2️⃣ Reorder it logically (top-to-bottom, left-to-right).
3️⃣ Fix OCR-related issues only:
   - broken or joined words
   - missing or extra spaces
   - misplaced punctuation
   - line breaks that interrupt sentences
4️⃣ Do NOT translate or paraphrase.
5️⃣ Preserve structure: paragraphs, numbering, and headings if possible.
6️⃣ Output only the cleaned, logically ordered text. No explanation.

OCR text:
-----------------------------
{prompt}
-----------------------------
"""
    else:
        enhanced_prompt = f"""
You are a translation quality assistant.

Your task:
- Improve the clarity, grammar, and fluency of this translated text.
- Keep the meaning identical.
- Output only the improved translation (no explanations).

Text:
-----------------------------
{prompt}
-----------------------------
"""

    try:
        res = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "You are an expert OCR and translation reconstruction assistant."},
                    {"role": "user", "content": enhanced_prompt}
                ],
                "temperature": 0.2,
                "max_tokens": 2000
            },
            timeout=40
        )
        res.raise_for_status()
        return res.json()["choices"][0]["message"]["content"].strip()

    except Exception as e:
        st.warning(f"Groq call failed: {e}")
        return None

# ================================================================
# OCR & Translation Helpers
# ================================================================
def run_ocr(image_bytes: bytes, creds):
    client = vision.ImageAnnotatorClient(credentials=creds)
    img = vision.Image(content=image_bytes)
    resp = client.document_text_detection(image=img)
    if resp.error.message:
        raise Exception(resp.error.message)
    return resp.full_text_annotation.text or ""

def run_translation(text, src, tgt, creds, parent):
    client = translate.TranslationServiceClient(credentials=creds)
    req = {"parent": parent, "contents": [text], "mime_type": "text/plain", "target_language_code": tgt}
    if src and src != "auto": req["source_language_code"] = src
    resp = client.translate_text(request=req)
    return resp.translations[0].translated_text

# ================================================================
# UI Components
# ================================================================
# ================================================================
# OCR & Translation UI Blocks (fixed version)
# ================================================================
def display_ocr_block():
    st.subheader("📄 OCR Extraction")
    image_file = st.file_uploader("Upload Image (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if image_file and credentials:
        image_bytes = image_file.read()
        st.image(Image.open(io.BytesIO(image_bytes)), caption="Uploaded Image", use_column_width=True)

        if st.button("🔍 Run OCR"):
            with st.spinner("Extracting text using Google Cloud Vision..."):
                text = run_ocr(image_bytes, credentials)
                st.session_state["extracted_text"] = text

    text_value = st.session_state.get("extracted_text", "")
    edited_text = st.text_area("📝 Editable OCR Text", value=text_value, height=ocr_area_height)
    st.session_state["extracted_text"] = edited_text

    if GROQ_API_KEY and st.button("🧩 Reconstruct & Clean OCR with Groq"):
        if edited_text.strip():
            with st.spinner("Reordering and cleaning OCR text using Groq..."):
                fixed = call_groq_llama(edited_text, GROQ_API_KEY, mode="ocr")
            if fixed:
                st.session_state["extracted_text"] = fixed
                st.success("✅ OCR text cleaned and structured by Groq")


def display_translate_block():
    st.subheader("🌐 Translate Text")
    text_in = st.text_area("Text to Translate", st.session_state.get("extracted_text", ""), height=translate_area_height)

    col1, col2 = st.columns(2)
    with col1:
        src = st.selectbox("Source Language", list(SUPPORTED_LANGUAGES.keys()),
                           format_func=lambda x: SUPPORTED_LANGUAGES[x])
    with col2:
        tgt = st.selectbox("Target Language", [k for k in SUPPORTED_LANGUAGES if k != 'auto'],
                           format_func=lambda x: SUPPORTED_LANGUAGES[x], index=1)

    if st.button("🌍 Run Translation"):
        if not (credentials and PROJECT_ID and text_in.strip()):
            st.error("Please load credentials, project ID, and enter text.")
            return

        with st.spinner("Translating with Google Cloud..."):
            translated = run_translation(text_in, src, tgt, credentials, parent)
            st.session_state["translated_text"] = translated
        st.success("✅ Translation complete")

    if "translated_text" in st.session_state:
        translated = st.session_state["translated_text"]
        st.text_area("Translated Output", translated, height=translate_area_height)

        if GROQ_API_KEY and st.button("✨ Polish Translation with Groq"):
            if translated.strip():
                with st.spinner("Improving translation fluency using Groq..."):
                    improved = call_groq_llama(translated, GROQ_API_KEY, mode="translate")
                if improved:
                    st.session_state["translated_text"] = improved
                    st.success("✅ Translation refined by Groq")


# ================================================================
# Layout Mode
# ================================================================
if mode == "Single Flow (OCR → Translate)":
    display_ocr_block()
    st.markdown("---")
    display_translate_block()
else:
    tab1, tab2 = st.tabs(["OCR", "Translator"])
    with tab1: display_ocr_block()
    with tab2: display_translate_block()

# ================================================================
# Footer
# ================================================================
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:hsl(var(--muted-foreground));font-size:0.875rem;'>Powered by Google Cloud + Groq Llama-3.1-8b-instant</p>", unsafe_allow_html=True)