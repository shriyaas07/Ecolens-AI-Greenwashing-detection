def generate_explanation(risk_level,
                         vague_count,
                         promotional_count,
                         inconsistencies):
    """
    Generate explanation for detected greenwashing risk.
    """

    reasons = []

    if vague_count > 0:
        reasons.append(f"{vague_count} vague sustainability claim(s) detected")

    if promotional_count > 0:
        reasons.append(f"{promotional_count} promotional claim(s) without supporting evidence")

    if len(inconsistencies) > 0:
        reasons.append(f"{len(inconsistencies)} inconsistencies between claims and ESG dataset")

    if not reasons:
        reasons.append("No significant greenwashing indicators detected")

    explanation = f"{risk_level} greenwashing risk due to: " + ", ".join(reasons) + "."

    return explanation