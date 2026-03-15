import gradio as gr
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import fitz


# Backend connection
from app import analyze_claim



# -----------------------------
# Analysis Function
# -----------------------------
def analyze_report(file):

    doc = fitz.open(file.name)

    text = ""
    for page in doc:
        text += page.get_text()

    sentences = text.split(".")

    measurable_count = 0
    vague_count = 0
    promo_count = 0
    neutral_count = 0

    risk_total = 0
    explanation = ""

    for s in sentences:

        s = s.strip()

        if len(s) < 20:
            continue

        result = analyze_claim(s)

        label = result["predicted_label"]

        if label == "measurable":
            measurable_count += 1

        elif label == "vague":
            vague_count += 1

        elif label == "promotional":
            promo_count += 1

        elif label == "neutral":
            neutral_count += 1

        if result["inconsistencies"]:
            for inc in result["inconsistencies"]:
                alerts.append({"Alert": inc["issue"]})

        
        alerts = []

        if risk_total > 6:
            alerts.append({
        "Alert": "High greenwashing risk detected."
    })

        elif risk_total > 3:
            alerts.append({
        "Alert": "Moderate greenwashing risk detected. Some sustainability statements lack measurable evidence."
    })

        # -----------------------------
        # Document Risk Calculation
        # -----------------------------

        total_claims = measurable_count + vague_count + promo_count + neutral_count

        if total_claims == 0:
            risk_total = 0

        else:

            vague_ratio = vague_count / total_claims
            promo_ratio = promo_count / total_claims
            measurable_ratio = measurable_count / total_claims

            risk_total = (
            vague_ratio * 6 +
            promo_ratio * 4 -
            measurable_ratio * 2
         )

            risk_total = max(0, risk_total)
            risk_total = min(risk_total, 10)
            risk_total = round(risk_total, 2)
        # -----------------------------
        # Explanation generation
        # -----------------------------

        if risk_total <= 3:
            explanation = (
        "The ESG report contains mostly measurable sustainability claims "
        "supported by quantifiable metrics. The likelihood of greenwashing "
        "appears relatively low based on the detected claim distribution."
    )

        elif risk_total <= 6:
            explanation = (
        "The report contains a mix of sustainability "
        "statements. Some claims lack clear metrics or supporting evidence, "
        "indicating a moderate risk of potential greenwashing."
    )

        else:
            explanation = (
        "The ESG report contains a high proportion of "
        "sustainability statements with limited measurable indicators. "
        "This pattern may indicate elevated greenwashing risk."
    )
    # -----------------------------
    # SUMMARY TABLE
    # -----------------------------

    summary_df = pd.DataFrame({
        "Metric": [
            "Total ESG Statements",
            "Measurable Claims",
            "Vague Claims",
            "Promotional Claims",
            "Neutral Statements"
        ],
        "Value": [
            measurable_count + vague_count + promo_count + neutral_count,
            measurable_count,
            vague_count,
            promo_count,
            neutral_count
        ]
    })

    alerts_df = pd.DataFrame(alerts)

    # -----------------------------
    # PIE CHART
    # -----------------------------

    pie_data = pd.DataFrame({
        "Category": ["Measurable", "Vague", "Promotional", "Neutral"],
        "Count": [
            measurable_count,
            vague_count,
            promo_count,
            neutral_count
        ]
    })

    pie = px.pie(
    pie_data,
    names="Category",
    values="Count",
    hole=0.5,
    color="Category",
    color_discrete_map={
        "Measurable": "#22c55e",
        "Vague": "#f59e0b",
        "Promotional": "#ef4444",
        "Neutral": "#3b82f6"
    }
)

    pie.update_layout(
    legend_title="Claim Type",
    legend=dict(font=dict(color="#1e293b")),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#f8fafc")
)
    pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f8fafc")
    )

    # -----------------------------
    # RISK GAUGE
    # -----------------------------

    if risk_total <= 3:
        risk_level = "Low Risk"
    elif risk_total <= 6:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=risk_total,
    title={"text": f"Greenwashing Risk Score ({risk_level})"},
    gauge={
        "axis": {"range": [0, 10]},
        "bar": {"color": "#23496C"},
        "steps": [
            {"range": [0, 3], "color": "#8cc09f"},
            {"range": [3, 6], "color": "#e8c486"},
            {"range": [6, 10], "color": "#da9292"}
        ]
    }
)) 
    gauge.update_layout(
    height=300,
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#0f172a")
)
    return(
    measurable_count + vague_count + promo_count + neutral_count,
    measurable_count,
    vague_count,
    promo_count,
    alerts_df,
    risk_total,
    explanation,
    pie,
    gauge
)


# -----------------------------
# CSS (EcoLens Design)
# -----------------------------
css = """

/* ---------------------------------------------------
MAIN BACKGROUND
--------------------------------------------------- */

body, html, .gradio-container, .gradio-app{
background: linear-gradient(
135deg,
#E9D9C5,
#E3CDB6
);
font-family:'Segoe UI',sans-serif;
color:#2F1B0C;
min-height:100vh;
}


/* ---------------------------------------------------
MAIN CONTENT AREA
--------------------------------------------------- */

.gradio-container{
max-width:1200px;
margin:auto;
padding:30px;
}


/* ---------------------------------------------------
HEADER
--------------------------------------------------- */

.header{
display:flex;
align-items:center;
font-size:34px;
font-weight:700;
margin-bottom:25px;
color:#4A2C17;
}

.header-bar{
width:6px;
height:34px;
background:#C56A2D;
margin-right:14px;
border-radius:4px;
}


/* ---------------------------------------------------
TABS (Overview / Analysis Dashboard)
--------------------------------------------------- */

button[data-testid="tab-button"]{
background:#C56A2D !important;
color:white !important;
border:none !important;
border-radius:10px !important;
padding:8px 18px !important;
margin-right:10px !important;
font-weight:600 !important;
box-shadow:0 3px 6px rgba(0,0,0,0.25);
}

button[data-testid="tab-button"]:hover{
background:#A95421 !important;
}


/* ---------------------------------------------------
SECTION TITLE
--------------------------------------------------- */

.section-title{
font-size:24px;
margin:15px 0 20px 0;
font-weight:600;
color:#4A2C17;
}


/* ---------------------------------------------------
CARD STYLE
--------------------------------------------------- */

.card{
background:#F4E8D8;
border:3px solid #6B3E26;
border-radius:16px;
padding:22px;
box-shadow:0 6px 12px rgba(0,0,0,0.25);
transition:0.25s ease;
}

.card:hover{
transform:translateY(-4px);
box-shadow:0 8px 16px rgba(0,0,0,0.3);
}



/* ---------------------------------------------------
BUTTON
--------------------------------------------------- */

button{
background:#C56A2D;
color:white;
border:none;
border-radius:10px;
padding:10px 20px;
font-weight:600;
box-shadow:0 4px 6px rgba(0,0,0,0.25);
}

button:hover{
background:#A95421;
}


/* ---------------------------------------------------
FILE UPLOAD
--------------------------------------------------- */

.gradio-file-upload{
background:#FFFFFF !important;
border:2px dashed #6B3E26 !important;
border-radius:12px !important;
padding:25px !important;
}


/* ---------------------------------------------------
KPI BOXES
--------------------------------------------------- */

input[type="number"]{
background:white;
border:1px solid #cbd5e1;
border-radius:10px;
padding:10px;
}


/* ---------------------------------------------------
TABLE
--------------------------------------------------- */

table{
background:white !important;
color:#2F1B0C !important;
border-radius:10px;
font-size:15px;
}

th{
background:#C56A2D !important;
color:white !important;
}

td{
border-bottom:1px solid #e2e8f0;
}


/* ---------------------------------------------------
TEXTBOX
--------------------------------------------------- */

textarea{
background:white !important;
color:#2F1B0C !important;
border-radius:10px;
border:1px solid #cbd5e1;
padding:12px;
}


/* ---------------------------------------------------
FOOTER
--------------------------------------------------- */

.footer{
margin-top:30px;
text-align:center;
font-size:14px;
color:#1f1209;
}

"""



# -----------------------------
# App Layout
# -----------------------------

with gr.Blocks(css=css, title="EcoLens AI") as app:

    gr.HTML("""
    <div class="header">
        <div class="header-bar"></div>
        EcoLens AI 
        ESG Greenwashing Detection Platform
    </div>
    """)
    
    # Overview Tab
    with gr.Tab("Overview"):

        with gr.Row():

        # Platform Overview
            with gr.Column():
                gr.HTML("""
            <div class="card">

                <h3>Platform Overview</h3>

                <p>
                EcoLens AI analyses ESG and sustainability reports to detect potential
                greenwashing claims using AI and verification logic.
                </p>

            </div>
            """)

        # Key Capabilities
            with gr.Column():
                gr.HTML("""
            <div class="card">

                <h3>Key Capabilities</h3>

                ⚠ Claim Extraction<br>
                ⚠ Risk Detection<br>
                ⚠ Explainable Insights

                
            </div>
            """)

        # Vision
            with gr.Column():
                gr.HTML("""
            <div class="card">

                <h3>Vision</h3>

                Improve transparency and accountability in corporate sustainability reporting.

                
            </div>
            """)
                     

    # Dashboard Tab
    with gr.Tab("Analysis Dashboard"):

        gr.HTML("<div class='section-title'>ESG Analysis Dashboard</div>")

    # Upload Section
        with gr.Row():

            file_input = gr.File(
            label="Upload ESG Report",
            file_types=[".pdf",".txt"]
        )

        analyze_btn = gr.Button("Run ESG Analysis")


    # Risk Section
        with gr.Row():

            risk_output = gr.Number(label="Greenwashing Risk Score")

            gauge_chart = gr.Plot(label="Risk Indicator")


    # KPI Metrics
        with gr.Row():

            total_box = gr.Number(label="Total ESG Statements")

            measurable_box = gr.Number(label="Measurable Claims")

            vague_box = gr.Number(label="Vague Claims")

            promo_box = gr.Number(label="Promotional Claims")


    # Claim Distribution
        with gr.Row():

            pie_chart = gr.Plot(label="Claim Distribution")


    # Alerts
        with gr.Row():

            alerts_output = gr.Dataframe(
            headers=["Alert"],
            label="Greenwashing Alerts"
        )


    # Explanation
        explanation_output = gr.Textbox(
        label="AI Explanation",
        lines=4
    )


        analyze_btn.click(
        analyze_report,
        inputs=file_input,
        outputs=[
            total_box,
            measurable_box,
            vague_box,
            promo_box,
            alerts_output,
            risk_output,
            explanation_output,
            pie_chart,
            gauge_chart
        ]
    )
    gr.HTML("<div class='footer'>EcoLens AI · ESG Transparency Analytics Tool</div>")

app.launch()