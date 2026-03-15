def map_claim_to_metric(sentence):
    """
    Map measurable ESG claims to metrics using keyword detection.
    """

    sentence_lower = sentence.lower()

    # Scope emissions
    if "scope 1" in sentence_lower:
        return "Scope1_emissions"

    elif "scope 2" in sentence_lower:
        return "Scope2_emissions"

    elif "scope 3" in sentence_lower:
        return "Scope3_emissions"

    # General emissions
    elif "carbon" in sentence_lower or "emission" in sentence_lower or "co2" in sentence_lower:
        return "Scope1_emissions"

    return None