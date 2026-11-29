RED_FLAGS = {
    "registration fee": 25,
    "security deposit": 25,
    "pay upfront": 30,
    "urgent payment": 20,
    "telegram only": 15,
    "whatsapp": 15,
    "guaranteed placement": 20,
    "outside the city": 25,
    "cannot visit": 25,
    "advance immediately": 30,
    "to reserve": 20,
    "payment screenshot": 20,
    "personal documents": 15,
    "no refund": 25,
    "aadhaar": 25,
    "bank details": 25,
    "otp": 35,
    "limited seats": 15,
    "pay now": 20,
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
    sample = "Pay registration fee immediately. Send Aadhaar card, bank details and OTP on WhatsApp."
    print(analyze_listing(sample))
