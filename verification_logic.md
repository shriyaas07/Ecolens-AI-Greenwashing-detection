
# Greenwashing Verification & Scoring Logic

## 1. System Overview

This module evaluates greenwashing risk by:

1. Mapping measurable claims to ESG indicators
2. Detecting inconsistencies between company claims and objective ESG data
3. Calculating a structured risk score
4. Generating explainable risk summaries

The system is modular and configurable.


------------------------------------------------------------

## 2. Claim Mapping Logic

Measurable claims are detected using:

- Numeric value extraction (e.g., 10%, 25, 40)
- Keyword-based metric mapping

Keyword → ESG Metric Mapping:

- "carbon" or "CO2" → carbon_emissions
- "renewable" → renewable_energy_usage
- "water" → water_usage
- "waste" or "recycle" → waste_reduction

This allows measurable sustainability claims to be linked with structured ESG data.


------------------------------------------------------------

## 3. Inconsistency Detection Rules

For measurable claims:

1. Extract numeric value from the sentence.
2. Map the sentence to an ESG indicator.
3. Compare claimed value with objective dataset value.
4. Apply 20% tolerance threshold.

If difference exceeds tolerance:
→ Flag as inconsistency.

Each inconsistency increases greenwashing risk.


------------------------------------------------------------

## 4. Risk Scoring Framework

Risk score is calculated using:

- Number of vague claims
- Number of promotional claims
- Number of inconsistencies detected

Scoring is configurable using scoring_rules.json.

Example configuration:

- Vague claims:
    Medium threshold: 1
    High threshold: 3
- Promotional claims:
    Medium threshold: 1
    High threshold: 3
- Each inconsistency adds 2 risk points

Risk Levels:

- 0–2  → Low Risk
- 3–5  → Medium Risk
- 6+   → High Risk


------------------------------------------------------------

## 5. Explanation Generation

The explanation module generates structured reasoning such as:

"High greenwashing risk due to:
1 vague sustainability claim,
1 promotional claim,
2 inconsistencies with ESG dataset."

This ensures transparency and explainability.


------------------------------------------------------------

## 6. Assumptions

- Sentence classification model provides correct labels.
- Objective ESG dataset is reliable.
- ESG metrics are standardized.
- Claims contain numeric values for measurable comparison.


------------------------------------------------------------

## 7. Limitations

- Keyword-based mapping (not full NLP semantic understanding)
- Fixed tolerance (20%)
- No industry-specific weighting yet
- No time-series verification

Future improvements may include:
- Industry-adjusted scoring
- Semantic claim matching
- Confidence calibration
- Time-based ESG verification


------------------------------------------------------------

End of Documentation
