# backend/translator.py
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
import torch
from langdetect import detect
from .localizer import localize_text

# Load model and tokenizer once
MODEL_NAME = "facebook/m2m100_418M"
tokenizer = M2M100Tokenizer.from_pretrained(MODEL_NAME)
model = M2M100ForConditionalGeneration.from_pretrained(MODEL_NAME)

# Move to GPU if available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

def translate_text(text, target_lang="fr", source_lang=None, region=None):
    try:
        # Detect source language if not provided
        if not source_lang:
            detected_lang = detect(text)
            source_lang = detected_lang

        # Set tokenizer source language
        tokenizer.src_lang = source_lang

        # Tokenize
        encoded = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=1024)
        encoded = {k: v.to(device) for k, v in encoded.items()}

        # Generate translation
        generated_tokens = model.generate(**encoded, forced_bos_token_id=tokenizer.get_lang_id(target_lang), max_length=1024)
        translated = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]

        # Apply regional localization if needed
        if region:
            translated = localize_text(translated, target_lang, region)

        return translated
    except Exception as e:
        return f"Translation failed: {str(e)}"