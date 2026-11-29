RED_FLAGS = {
    "registration fee": 25,
    "security deposit": 25,
    "pay upfront": 30,
    "urgent payment": 20,
    "telegram only": 15,
    "whatsapp interview": 15,
    "guaranteed placement": 20,
}

def analyze_listing(text: str) -> dict:
    lowered = text.lower()
    score = 0
    matched = []
    for phrase, points in RED_FLAGS.items():
        if phrase in lowered:
            score += points
            matched.append(phrase)
    risk = "Low" if score < 25 else "Medium" if score < 50 else "High"
    return {"risk_score": min(score, 100), "risk_level": risk, "flags_found": matched}

if __name__ == "__main__":
    sample = "Urgent payment needed for registration fee via WhatsApp interview."
    print(analyze_listing(sample))
