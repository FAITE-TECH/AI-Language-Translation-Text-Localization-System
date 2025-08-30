# 🌍 AI Language Translation & Text Localization System

An AI-powered document translation and localization platform built with **Streamlit**, **Hugging Face Transformers**, and **Python**. This system enables automatic translation of customer contracts, product manuals, and other documents across multiple languages, with support for regional localization (e.g., `en-US` vs `en-GB`, `pt-BR` vs `pt-PT`).

Perfect for global businesses aiming to maintain consistent, culturally appropriate messaging across international markets.

---

## ✨ Features

- 🔤 **Translate** text from any language to over 100 languages using AI
- 🌐 **Localize** content for regional variants (e.g., spelling, formatting)
- 📎 **Support for multiple file types**: PDF, DOCX, TXT
- 🤖 Powered by **Facebook M2M100** (multilingual AI model)
- 💬 Preserves context and meaning in translation
- ⬇️ Download translated text as `.txt`
- 🖼️ Simple, user-friendly **Streamlit web interface**

---

## 📁 File Structure

```
language_translation_system/
│
├── app.py # Main Streamlit frontend
├── backend/
│ ├── translator.py # AI translation using M2M100
│ ├── localizer.py # Regional formatting (e.g., color → colour)
│ └── utils.py # File parsing: PDF, DOCX, TXT
├── models/
│ └── m2m100/ # (Optional) Cached model files
├── uploads/
│ └── temp/ # Temporary storage for uploads
├── output/
│ └── translated/ # Saved translated outputs
├── config/
│ └── languages.json # Supported languages and codes
├── test_samples/ # Sample files for testing (optional)
├── requirements.txt # Python dependencies
└── README.md # This file
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/language-translation-system.git
cd language-translation-system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the App

```bash
streamlit run app.py
```

---

🛠️ How to Use

1.  Upload a document (PDF, DOCX, or TXT)
2.  Select the target language (e.g., es for Spanish, fr for French)
3.  (Optional) Enter a region code (e.g., en-GB for British English)
4.  Click 🚀 Translate
5.  View the result and download the translated text
    📝 Note: Long documents are truncated to 5000 characters for demo purposes.

---

## ✅ How to Use This README

1. Save this as `README.md` in your project root.
2. Customize:
   - Replace `your-username`, `youremail@example.com`, and GitHub link.
   - Add a `LICENSE` file if needed (MIT recommended).
3. Commit and push to GitHub or share with your team.

---

Let me know if you'd like:

- A **Dockerfile** version
- A **hosted demo link** (e.g., Streamlit Community Cloud)
- A **CI/CD pipeline** (GitHub Actions)
- A **production-grade API backend** (FastAPI + Celery)

---

### Outputs

![alt text](image.png)

![alt text](image-1.png)
