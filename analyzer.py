# analyzer.py - Password Strength Logic
import re
import math

def calculate_entropy(password):
    charset = 0
    if re.search(r'[a-z]', password): charset += 26
    if re.search(r'[A-Z]', password): charset += 26
    if re.search(r'[0-9]', password): charset += 10
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password): charset += 32
    if charset == 0:
        return 0
    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)

def get_strength_score(password):
    score = 0
    feedback = []
    if len(password) >= 8:  score += 20
    if len(password) >= 12: score += 15
    if len(password) >= 16: score += 10
    else: feedback.append("Use 16+ characters")
    if re.search(r'[a-z]', password): score += 10
    if re.search(r'[A-Z]', password): score += 10
    else: feedback.append("Add uppercase letters")
    if re.search(r'[0-9]', password): score += 10
    else: feedback.append("Add numbers")
    if re.search(r'[!@#$%^&*]', password): score += 15
    else: feedback.append("Add special characters (!@#$...)")
    if re.search(r'(.)\1{2,}', password): score -= 10
    score = max(0, min(100, score))
    if score >= 80:   label = "Very Strong 💪"
    elif score >= 60: label = "Strong ✅"
    elif score >= 40: label = "Fair ⚠️"
    else:             label = "Weak ❌"
    entropy = calculate_entropy(password)
    return {
        "score": score,
        "label": label,
        "entropy": entropy,
        "feedback": feedback,
        "length": len(password)
    }
