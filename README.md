# OCR + Translator 🌐

A modern web application that extracts text from images using Google Cloud Vision OCR and translates it across 27+ languages with AI-powered refinement using Groq's Llama-3.1-8b-instant.

**🔗 Live Demo:** [https://ocr-translator.onrender.com/](https://ocr-translator.onrender.com/)

---

## ✨ Features

- **📸 Advanced OCR**: Extract text from images using Google Cloud Vision API with high accuracy
- **🌍 Multi-Language Translation**: Support for 27+ languages including:
  - Indian languages: Hindi, Telugu, Tamil, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Odia, Urdu, Nepali, Sinhala
  - European languages: English, French, Spanish, German, Italian, Russian, Portuguese
  - Asian languages: Chinese, Japanese, Korean, Thai, Indonesian
  - Arabic
- **🧩 AI-Powered Text Reconstruction**: Groq Llama-3.1 intelligently reorders and cleans OCR output
- **✨ Translation Refinement**: Enhance translation quality and fluency with AI assistance
- **🎨 Modern UI**: Clean, responsive interface inspired by shadcn/ui design system
- **⚙️ Flexible Workflow**: Choose between single-flow or tabbed interface modes

---

## 🚀 Getting Started

### Prerequisites

Before running the application, you'll need:

1. **Google Cloud Platform Account**
   - Enable Cloud Vision API
   - Enable Cloud Translation API
   - Create a service account and download the JSON credentials

2. **Groq API Key** (Optional, for AI refinement features)
   - Sign up at [console.groq.com](https://console.groq.com)
   - Generate an API key

### Installation

1. **Clone the repository**
```bash
   git clone <your-repo-url>
   cd ocr-translator
```

2. **Install dependencies**
```bash
   pip install -r requirements.txt
```

3. **Run the application**
```bash
   streamlit run app.py
```

4. **Access the app**
   - Open your browser and navigate to `http://localhost:8501`

---

## 📋 Usage Guide

### Initial Setup

1. **Upload Google Service Account JSON**
   - Click the file uploader in the sidebar
   - Select your downloaded service account JSON file

2. **Enter GCP Project ID**
   - Input your Google Cloud Project ID

3. **Add Groq API Key** (Optional)
   - Enter your Groq API key for AI-powered features

### OCR Workflow

1. **Upload Image**
   - Click "Upload Image (JPG/PNG)"
   - Select an image containing text

2. **Extract Text**
   - Click "🔍 Run OCR"
   - Wait for Google Cloud Vision to process the image

3. **Clean & Reconstruct** (Optional)
   - Edit the extracted text manually if needed
   - Click "🧩 Reconstruct & Clean OCR with Groq" to auto-fix ordering and OCR errors

### Translation Workflow

1. **Enter Text**
   - Use the extracted OCR text or paste your own

2. **Select Languages**
   - Choose source language (or use "Auto-detect")
   - Select target language

3. **Translate**
   - Click "🌍 Run Translation"
   - View the translated output

4. **Polish Translation** (Optional)
   - Click "✨ Polish Translation with Groq" to improve fluency and grammar

---

## 🛠️ Technical Stack

- **Frontend**: Streamlit with custom CSS (shadcn/ui inspired)
- **OCR Engine**: Google Cloud Vision API
- **Translation Service**: Google Cloud Translation API v3
- **AI Enhancement**: Groq Llama-3.1-8b-instant
- **Language**: Python 3.8+

### Key Dependencies
```
streamlit
google-cloud-vision
google-cloud-translate
google-auth
Pillow
requests
```

---

## 🎨 Interface Modes

### Single Flow Mode
- Linear workflow: OCR → Edit → Translate
- Best for quick, sequential operations

### Tabbed Mode
- Separate tabs for OCR and Translation
- Ideal for batch processing or switching between tasks

---

## 🔧 Configuration Options

- **OCR Box Height**: Adjust the text area size for OCR output (150-800px)
- **Translation Box Height**: Customize translation text area size (150-800px)
- **Translation Location**: Set Google Cloud region (default: "global")

---

## 🌟 AI Features Explained

### OCR Reconstruction
The Groq-powered OCR cleanup:
- Reorders text blocks logically (top-to-bottom, left-to-right)
- Fixes broken or joined words
- Corrects spacing and punctuation issues
- Preserves document structure (paragraphs, headings, numbering)
- **Does NOT translate** - only cleans OCR artifacts

### Translation Polishing
The AI translation refinement:
- Improves grammar and sentence structure
- Enhances natural fluency
- Maintains original meaning
- Fixes awkward phrasings

---

## 📝 Use Cases

- **Document Digitization**: Convert printed documents to editable text
- **Multilingual Communication**: Translate business documents, emails, or correspondence
- **Education**: Translate study materials and research papers
- **Travel**: Understand signs, menus, and documents in foreign languages
- **Accessibility**: Convert images to text for screen readers

---

## 🔒 Privacy & Security

- All credentials are handled securely through Streamlit's session state
- No data is stored permanently on the server
- Google Cloud and Groq API calls are made directly from the application
- Uploaded images are processed in memory and not saved

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- **Google Cloud Platform** for Vision and Translation APIs
- **Groq** for lightning-fast Llama inference
- **Streamlit** for the amazing web framework
- **shadcn/ui** for design inspiration

---
