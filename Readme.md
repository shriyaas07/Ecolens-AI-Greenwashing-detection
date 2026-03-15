EcoLens AI — ESG Greenwashing Detection Platform

# Overview

EcoLens AI is an artificial intelligence platform designed to analyze ESG and sustainability reports and detect potential greenwashing claims. The system uses natural language processing and transformer-based models to classify statements, detect inconsistencies, and generate risk scores indicating the likelihood of greenwashing.

The platform provides an interactive dashboard built with Gradio that allows users to upload ESG reports and receive automated insights about the credibility and transparency of sustainability claims.

# Key Features

- Claim Extraction
Automatically identifies ESG-related statements from sustainability reports.
- Claim Classification
Classifies statements into measurable, vague, promotional, or other relevant categories.
- Greenwashing Risk Scoring
Calculates a risk score based on claim types, inconsistencies, and reporting patterns.
- Inconsistency Detection
Identifies contradictions between sustainability claims and reported metrics.
- Explainable Insights
Provides explanations for detected risks and highlights suspicious claims.
- Interactive Dashboard
A web-based interface that allows users to upload reports and visualize ESG analysis results.

# Project Architecture
The system consists of several components:
- Transformer-based NLP model for ESG text classification
- Claim extraction and mapping module
- Inconsistency detection engine
- Greenwashing risk scoring engine
- Explanation generator
- Gradio dashboard interface

# System Workflow
ESG Report Input
        │
        ▼
Text Extraction
        │
        ▼
Claim Detection
        │
        ▼
Claim Classification
(Measurable / Vague / Promotional)
        │
        ▼
Inconsistency Detection
        │
        ▼
Greenwashing Risk Scoring
        │
        ▼
Explainable Insights Generation
        │
        ▼
Interactive Dashboard Visualization

# System Workflow

The EcoLens AI platform follows a structured pipeline to analyze ESG reports and detect potential greenwashing.

1. ESG Report Input
Users upload sustainability or ESG reports through the interactive dashboard.

2. Text Extraction
Relevant ESG-related statements are extracted from the uploaded document.

3. Claim Detection
The system identifies statements that represent sustainability claims.

4. Claim Classification
A transformer-based model classifies claims into categories such as measurable, vague, or promotional.

5. Inconsistency Detection
The system checks for inconsistencies between reported metrics and sustainability claims.

6. Greenwashing Risk Scoring
A scoring engine calculates the likelihood of greenwashing based on detected patterns.

7. Explanation Generation
The system generates interpretable explanations for the risk score.

8. Dashboard Visualization
Results are presented through an interactive dashboard with metrics, charts, and alerts.

# Technologies Used
- Python
- PyTorch
- Transformers
- Scikit-learn
- Pandas
- Plotly
- Gradio