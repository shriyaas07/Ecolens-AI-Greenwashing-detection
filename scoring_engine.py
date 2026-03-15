import json


def load_rules():
    with open("scoring_rules.json", "r", encoding="utf-8") as f:
        return json.load(f)


def calculate_risk(classified_sentences, inconsistencies):
    """
    Calculate greenwashing risk score based on
    vague claims, promotional claims, and inconsistencies.
    """

    rules = load_rules()

    vague_count = sum(1 for s in classified_sentences if s["label"] == "vague")
    promotional_count = sum(1 for s in classified_sentences if s["label"] == "promotional")

    risk_score = 0

    # Vague scoring
    if vague_count >= rules["vague"]["high_threshold"]:
        risk_score += rules["vague"]["high_weight"]

    elif vague_count >= rules["vague"]["medium_threshold"]:
        risk_score += rules["vague"]["medium_weight"]

    # Promotional scoring
    if promotional_count >= rules["promotional"]["high_threshold"]:
        risk_score += rules["promotional"]["high_weight"]

    elif promotional_count >= rules["promotional"]["medium_threshold"]:
        risk_score += rules["promotional"]["medium_weight"]

    # Inconsistency scoring
    risk_score += len(inconsistencies) * rules["inconsistency"]["weight"]

    # Cap score so it never exceeds the designed 0–10 scale
    risk_score = min(risk_score, 10)

    # Assign risk level
    if risk_score <= rules["risk_levels"]["low_max"]:
        risk_level = "Low"

    elif risk_score <= rules["risk_levels"]["medium_max"]:
        risk_level = "Medium"

    else:
        risk_level = "High"

    return risk_score, risk_level