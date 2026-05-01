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


"""from jiwer import wer
import re

def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def calculate_wer(reference, prediction):
    return wer(normalize(reference), normalize(prediction))"""

import re

def normalize_text(text):
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()

def calculate_wer(reference, hypothesis):
    ref = normalize_text(reference).split()
    hyp = normalize_text(hypothesis).split()

    d = [[0] * (len(hyp)+1) for _ in range(len(ref)+1)]

    for i in range(len(ref)+1):
        d[i][0] = i
    for j in range(len(hyp)+1):
        d[0][j] = j

    for i in range(1, len(ref)+1):
        for j in range(1, len(hyp)+1):
            cost = 0 if ref[i-1] == hyp[j-1] else 1
            d[i][j] = min(
                d[i-1][j] + 1,
                d[i][j-1] + 1,
                d[i-1][j-1] + cost
            )

    return round(d[len(ref)][len(hyp)] / len(ref), 3)

def calculate_cer(reference, hypothesis):
    ref = list(reference.replace(" ", ""))
    hyp = list(hypothesis.replace(" ", ""))

    d = [[0] * (len(hyp)+1) for _ in range(len(ref)+1)]

    for i in range(len(ref)+1):
        d[i][0] = i
    for j in range(len(hyp)+1):
        d[0][j] = j

    for i in range(1, len(ref)+1):
        for j in range(1, len(hyp)+1):
            cost = 0 if ref[i-1] == hyp[j-1] else 1
            d[i][j] = min(
                d[i-1][j] + 1,
                d[i][j-1] + 1,
                d[i-1][j-1] + cost
            )

    return round(d[len(ref)][len(hyp)] / len(ref), 3)