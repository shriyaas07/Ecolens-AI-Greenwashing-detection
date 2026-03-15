from claim_mapping import map_claim_to_metric


def detect_inconsistencies(classified_sentences, objective_data):
    """
    Compare measurable claims with objective ESG dataset
    to detect contradictions.
    """

    inconsistencies = []

    for item in classified_sentences:

        # Only check measurable claims
        if item["label"] != "measurable":
            continue

        sentence = item["sentence"]

        metric = map_claim_to_metric(sentence)

        if metric is None:
            continue

        rows = objective_data[objective_data["metric"] == metric]

        for _, row in rows.iterrows():

            yoy_change = row["YoY_change_%"]

            if "reduce" in sentence.lower() or "decrease" in sentence.lower():

                if yoy_change > 0:

                    inconsistencies.append({
                        "company": row["company"],
                        "metric": metric,
                        "year": row["year"],
                        "issue": "Claim says reduction but dataset shows increase"
                    })

    return inconsistencies