"""from jiwer import wer

def calculate_wer(reference, prediction):

    error = wer(reference, prediction)

    return error"""

"""from jiwer import wer

def normalize(text):
    return text.lower().strip()


def calculate_wer(reference, prediction):
    reference = normalize(reference)
    prediction = normalize(prediction)

    error = wer(reference, prediction)
    return error"""


from jiwer import wer
import re

def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def calculate_wer(reference, prediction):
    return wer(normalize(reference), normalize(prediction))