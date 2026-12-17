
def compute_score(answers):
    total = sum(answers)
    max_score = len(answers) * 3
    pct = (total / max_score) * 100
    if pct < 25: level = "Low Stress"
    elif pct < 50: level = "Moderate Stress"
    elif pct < 75: level = "High Stress"
    else: level = "Severe Stress"
    return total, level, round(pct, 1)
