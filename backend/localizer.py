# backend/localizer.py
# Simulate regional localization (spelling, formatting, etc.)

def localize_text(text, target_lang, region=None):
    replacements = {
        ("en-US", "color"): ("en-GB", "colour"),
        ("en-US", "center"): ("en-GB", "centre"),
        ("en-US", "organize"): ("en-GB", "organise"),
        ("en-US", "meter"): ("en-GB", "metre")
    }

    if region == "en-GB":
        for (lang, us_word), (reg, uk_word) in replacements.items():
            if lang == target_lang:
                text = text.replace(us_word, uk_word)
    
    # Add more localization rules as needed
    return text