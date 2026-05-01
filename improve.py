"""import language_tool_python

tool = language_tool_python.LanguageTool('en-US')

def improve_text(text):
    matches = tool.check(text)
    corrected = language_tool_python.utils.correct(text, matches)
    return corrected"""

"""def remove_repetition(text):
    words = text.split()
    cleaned = []

    for word in words:
        if not cleaned or word != cleaned[-1]:
            cleaned.append(word)

    return " ".join(cleaned)


def improve_text(text):
    return remove_repetition(text)"""


"""import re
def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def process_english(text):
    text = clean_text(text)
    if not text.endswith((".", "?", "!")):
        text += "."
    return text

def improve_text(text, lang):

    if not text:
        return text

    if lang == "en":
        return process_english(text)
    else:
        return clean_text(text)"""


import re

def clean_text(text):
    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def improve_text(text, lang):
    if not text:
        return text

    text = clean_text(text)

    # Only small safe improvements
    if lang == "en":

        # Fix common mistakes (only lowercase patterns)
        corrections = {
            "helo": "hello",
            "im": "I'm",
            "dont": "don't"
        }

        for wrong, correct in corrections.items():
            text = re.sub(rf"\b{wrong}\b", correct, text, flags=re.IGNORECASE)

        # Capitalize first letter ONLY if fully lowercase sentence
        if text.islower():
            text = text.capitalize()

        # Add punctuation if missing
        if not text.endswith((".", "?", "!")):
            text += "."

    return text