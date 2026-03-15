import pandas as pd

from inference import predict
from inconsistency_detection import detect_inconsistencies
from scoring_engine import calculate_risk
from explanation_generator import generate_explanation
import plotly.graph_objects as go

def create_risk_gauge(score):

    score = round(score,1)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={'text': "Greenwashing Risk Score"},
        gauge={
            'axis': {'range': [0,10]},
            'bar': {'color': "#10b981"},
            'steps': [
                {'range': [0,3], 'color': "#bbf7d0"},
                {'range': [3,7], 'color': "#fde68a"},
                {'range': [7,10], 'color': "#fca5a5"}
            ]
        }
    ))

    fig.update_layout(height=280)

    return fig

def analyze_claim(sentence):

    # Step 1 — Run model prediction
    prediction = predict(sentence)
    label = prediction["label"]
    confidence = prediction["confidence"]

    # Step 2 — Convert to classified sentence format
    classified_sentences = [
        {
            "sentence": sentence,
            "label": label
        }
    ]

    # Step 3 — Load ESG dataset
    objective_data = pd.read_csv("objective_esg_dataset.csv")

    # Step 4 — Detect inconsistencies
    inconsistencies = detect_inconsistencies(
        classified_sentences,
        objective_data
    )

    # Step 5 — Calculate risk score
    risk_score, risk_level = calculate_risk(
        classified_sentences,
        inconsistencies
    )

    # Step 6 — Count labels
    vague_count = sum(
        1 for s in classified_sentences if s["label"] == "vague"
    )

    promotional_count = sum(
        1 for s in classified_sentences if s["label"] == "promotional"
    )

    # Step 7 — Generate explanation
    explanation = generate_explanation(
        risk_level,
        vague_count,
        promotional_count,
        inconsistencies
    )

    # Step 8 — Final output
    result = {
        "sentence": sentence,
        "predicted_label": label,
        "confidence": confidence,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "inconsistencies": inconsistencies,
        "explanation": explanation
    }

    return result


if __name__ == "__main__":

    test_sentence = "We reduced carbon emissions by 18% in FY2023"

    result = analyze_claim(test_sentence)

    print("\nFINAL ESG ANALYSIS RESULT\n")

    for key, value in result.items():
        print(f"{key}: {value}")

    gauge = create_risk_gauge(result["risk_score"])
    gauge.show()

from interface import app

app.launch()