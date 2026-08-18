EMERGENCY_KEYWORDS = [
    "chest pain", "heart attack", "stroke",
    "can't breathe", "shortness of breath",
    "unconscious", "bleeding heavily"
]

def detect_emergency(text):
    text = text.lower()
    return any(word in text for word in EMERGENCY_KEYWORDS)