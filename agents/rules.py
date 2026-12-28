"""Clinical keyword rules. Illustrative drafts that need clinical review, not a validated tool."""
import re

CONDITIONS = {"Heart failure": r"heart failure|\bHF\b|\bCHF\b", "COPD": r"\bCOPD\b",
              "Diabetes": r"diabet|\bDM\b", "Stroke": r"stroke|\bCVA\b",
              "Joint replacement": r"(knee|hip) (replacement|arthroplasty)", "Wound": r"wound|ulcer"}
HIGH_ALERT = {"Anticoagulant": r"apixaban|warfarin|rivaroxaban|enoxaparin", "Insulin": r"insulin",
              "Diuretic": r"furosemide|torsemide|bumetanide", "Opioid": r"oxycodone|hydrocodone|morphine",
              "Antiplatelet": r"clopidogrel|aspirin"}
WARNING_SIGNS = {"Low oxygen": r"spo2[^.\n]*?\b([5-8]\d)\s?%",
                 "Possible DVT": r"calf[^.;\n]{0,25}?\b(pain|tight|swell|swollen|tender)|(pain|tight|swell|swollen|tender)\w*[^.;\n]{0,15}?\bcalf",
                 "Breathing lying flat": r"sleep\w* (upright|in the recliner)|lying flat",
                 "Swallowing risk": r"cough\w* (with|on) (thin )?liquids",
                 "Chest pain": r"chest pain"}
REQUIRED_DOCUMENTS = ["face_to_face_note", "physician_order", "medication_list", "insurance_authorization"]
NEGATION = re.compile(r"\b(no|denies|without|negative for)\b[^.;\n]*$", re.I)

def find(patterns, text):
    """Return {label: source sentence}, skipping simple negations such as 'denies chest pain'."""
    found = {}
    for sentence in re.split(r"(?<=[.!?])\s+|\n", text):
        for label, pattern in patterns.items():
            match = re.search(pattern, sentence, re.I)
            if match and not NEGATION.search(sentence[:match.start()]):
                found.setdefault(label, sentence.strip())
    return found
