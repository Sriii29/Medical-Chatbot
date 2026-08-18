BLOCKED = ["dosage", "tablet", "mg", "medicine name"]

def safety_check(text):
    text = text.lower()
    return not any(word in text for word in BLOCKED)