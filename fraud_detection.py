import streamlit as st
import pandas as pd
import joblib

# =============================================================
# Page Config
# =============================================================
st.set_page_config(
    page_title="Sentry | Fraud Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================
# Design tokens & global styling
# =============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

:root{
    --bg:            #0B1220;
    --surface:       #121B2E;
    --surface-alt:   #17223A;
    --border:        #22304A;
    --text-primary:  #E7ECF5;
    --text-muted:    #8CA0BE;
    --teal:          #2DD4BF;
    --teal-dim:      rgba(45,212,191,0.14);
    --red:           #F2555A;
    --red-dim:       rgba(242,85,90,0.14);
}

html, body, [class*="css"]{
    font-family: 'Inter', sans-serif;
    color: var(--text-primary);
}

.stApp{
    background:
        radial-gradient(circle at 15% 0%, rgba(45,212,191,0.06), transparent 40%),
        var(--bg);
}

/* Hide default chrome */
#MainMenu, footer, header{visibility:hidden;}

/* Sidebar */
section[data-testid="stSidebar"]{
    background: var(--surface);
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] .block-container{
    padding-top: 2rem;
}

/* Headings */
h1, h2, h3{
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.01em;
}

/* Masthead */
.sentry-header{
    display:flex;
    align-items:center;
    gap:14px;
    padding-bottom: 6px;
}
.sentry-badge{
    width:44px; height:44px;
    border-radius:12px;
    background: linear-gradient(135deg, var(--teal), #14b8a6);
    display:flex; align-items:center; justify-content:center;
    font-size:22px;
    box-shadow: 0 0 24px rgba(45,212,191,0.35);
    flex-shrink:0;
}
.sentry-title{
    font-family:'Space Grotesk', sans-serif;
    font-size:26px;
    font-weight:700;
    margin:0;
    line-height:1.1;
}
.sentry-subtitle{
    color: var(--text-muted);
    font-size:14px;
    margin:2px 0 0 0;
}
.eyebrow{
    font-family:'IBM Plex Mono', monospace;
    font-size:11px;
    letter-spacing:0.12em;
    text-transform:uppercase;
    color: var(--teal);
    margin-bottom:4px;
    display:block;
}

/* Cards */
.card{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 16px;
}
.card-tight{
    padding: 16px 18px;
}

/* Metric strip */
.stat{
    font-family:'IBM Plex Mono', monospace;
}
.stat-label{
    color: var(--text-muted);
    font-size:12px;
    text-transform:uppercase;
    letter-spacing:0.06em;
}
.stat-value{
    font-size:20px;
    font-weight:600;
    color: var(--text-primary);
}

/* Verdict banners */
.verdict{
    border-radius: 14px;
    padding: 20px 24px;
    display:flex;
    align-items:center;
    gap:16px;
    margin-bottom: 18px;
    border: 1px solid;
}
.verdict-fraud{
    background: var(--red-dim);
    border-color: rgba(242,85,90,0.4);
}
.verdict-genuine{
    background: var(--teal-dim);
    border-color: rgba(45,212,191,0.4);
}
.verdict-icon{ font-size:30px; }
.verdict-text h3{ margin:0; font-size:19px; }
.verdict-text p{ margin:2px 0 0 0; color:var(--text-muted); font-size:13px; }

/* Buttons */
.stButton > button{
    background: linear-gradient(135deg, var(--teal), #14b8a6);
    color: #06201C;
    font-weight:600;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    width:100%;
    font-family:'Space Grotesk', sans-serif;
    letter-spacing:0.01em;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover{
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(45,212,191,0.25);
}

/* Inputs */
div[data-baseweb="select"] > div, .stNumberInput input{
    background: var(--surface-alt) !important;
    border-color: var(--border) !important;
    color: var(--text-primary) !important;
    border-radius: 8px !important;
}
label{
    color: var(--text-muted) !important;
    font-size: 13px !important;
}

/* Table */
.stDataFrame{
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow:hidden;
}

/* Divider */
hr{ border-color: var(--border) !important; }

.footnote{
    color: var(--text-muted);
    font-size: 12px;
    font-family: 'IBM Plex Mono', monospace;
}
</style>
""", unsafe_allow_html=True)


# =============================================================
# Header
# =============================================================
st.markdown("""
<div class="sentry-header">
    <div class="sentry-badge">🛡️</div>
    <div>
        <p class="sentry-title">Sentry Fraud Detection</p>
        <p class="sentry-subtitle">Real-time transaction risk scoring</p>
    </div>
</div>
""", unsafe_allow_html=True)
st.write("")

# =============================================================
# Load Model
# =============================================================
@st.cache_resource
def load_model():
    try:
        model = joblib.load("fraud_detection_model.pkl")
        return model, None
    except Exception as e:
        return None, str(e)

model, error = load_model()

status_col1, status_col2 = st.columns([1, 5])
with status_col1:
    if error:
        st.markdown('<span class="eyebrow" style="color:var(--red);">● MODEL OFFLINE</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="eyebrow">● MODEL READY</span>', unsafe_allow_html=True)

if error:
    st.error(f"Model loading failed: {error}")
    st.stop()

st.divider()

# =============================================================
# Sidebar — Transaction Inputs
# =============================================================
with st.sidebar:
    st.markdown('<span class="eyebrow">Transaction Details</span>', unsafe_allow_html=True)
    st.markdown("### Enter Parameters")
    st.write("")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"]
    )
    amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0, step=100.0)

    st.markdown("**Origin Account**")
    oldbalanceOrg = st.number_input("Old Balance (Origin)", min_value=0.0, value=5000.0, step=100.0)
    newbalanceOrig = st.number_input("New Balance (Origin)", min_value=0.0, value=4000.0, step=100.0)

    st.markdown("**Destination Account**")
    oldbalanceDest = st.number_input("Old Balance (Destination)", min_value=0.0, value=1000.0, step=100.0)
    newbalanceDest = st.number_input("New Balance (Destination)", min_value=0.0, value=2000.0, step=100.0)

    st.write("")
    predict_clicked = st.button("Analyze Transaction  →")

# =============================================================
# Feature Engineering
# =============================================================
balanceDiffOrig = oldbalanceOrg - newbalanceOrig
balanceDiffDest = newbalanceDest - oldbalanceDest

# =============================================================
# Main Panel
# =============================================================
def risk_gauge_svg(probability: float, is_fraud: bool) -> str:
    """Render a semicircular risk gauge as inline SVG."""
    pct = max(0.0, min(1.0, probability))
    angle = 180 * pct
    import math
    r = 90
    cx, cy = 110, 110
    end_x = cx + r * math.cos(math.radians(180 - angle))
    end_y = cy - r * math.sin(math.radians(180 - angle))
    large_arc = 1 if angle > 180 else 0
    color = "#F2555A" if is_fraud else "#2DD4BF"

    return f"""
    <svg width="220" height="130" viewBox="0 0 220 130" xmlns="http://www.w3.org/2000/svg">
        <path d="M 20 110 A 90 90 0 0 1 200 110" fill="none" stroke="#22304A" stroke-width="14" stroke-linecap="round"/>
        <path d="M 20 110 A 90 90 0 0 1 {end_x:.1f} {end_y:.1f}" fill="none" stroke="{color}" stroke-width="14" stroke-linecap="round"/>
        <circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="7" fill="{color}" />
        <text x="110" y="105" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="28" font-weight="600" fill="#E7ECF5">{pct*100:.1f}%</text>
        <text x="110" y="124" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" fill="#8CA0BE" letter-spacing="1">FRAUD PROBABILITY</text>
    </svg>
    """

if predict_clicked:
    try:
        input_data = pd.DataFrame([{
            "type": transaction_type,
            "amount": amount,
            "oldbalanceOrg": oldbalanceOrg,
            "newbalanceOrig": newbalanceOrig,
            "oldbalanceDest": oldbalanceDest,
            "newbalanceDest": newbalanceDest,
            "balanceDiffOrig": balanceDiffOrig,
            "balanceDiffDest": balanceDiffDest
        }])

        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1] if hasattr(model, "predict_proba") else 0.0
        is_fraud = prediction == 1

        left, right = st.columns([1.3, 1], gap="large")

        with left:
            if is_fraud:
                st.markdown("""
                <div class="verdict verdict-fraud">
                    <div class="verdict-icon">🚨</div>
                    <div class="verdict-text">
                        <h3>Fraudulent transaction detected</h3>
                        <p>This transaction matches high-risk fraud patterns. Recommend manual review or block.</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="verdict verdict-genuine">
                    <div class="verdict-icon">✅</div>
                    <div class="verdict-text">
                        <h3>Transaction looks genuine</h3>
                        <p>No significant fraud indicators found in this transaction.</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown('<span class="eyebrow">Transaction Summary</span>', unsafe_allow_html=True)
            st.markdown('<div class="card card-tight">', unsafe_allow_html=True)
            st.dataframe(input_data, width="stretch", hide_index=True)
            st.markdown('</div>', unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)
            with m1:
                st.markdown(f"""<div class="card card-tight stat">
                    <div class="stat-label">Δ Origin Balance</div>
                    <div class="stat-value">{balanceDiffOrig:,.2f}</div>
                </div>""", unsafe_allow_html=True)
            with m2:
                st.markdown(f"""<div class="card card-tight stat">
                    <div class="stat-label">Δ Dest. Balance</div>
                    <div class="stat-value">{balanceDiffDest:,.2f}</div>
                </div>""", unsafe_allow_html=True)
            with m3:
                st.markdown(f"""<div class="card card-tight stat">
                    <div class="stat-label">Amount</div>
                    <div class="stat-value">{amount:,.2f}</div>
                </div>""", unsafe_allow_html=True)

        with right:
            st.markdown('<span class="eyebrow">Risk Score</span>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="card" style="display:flex;justify-content:center;">{risk_gauge_svg(probability, is_fraud)}</div>',
                unsafe_allow_html=True
            )
            confidence_label = "High" if abs(probability - 0.5) > 0.35 else "Moderate" if abs(probability - 0.5) > 0.15 else "Low"
            st.markdown(f"""
            <div class="card card-tight stat">
                <div class="stat-label">Model Confidence</div>
                <div class="stat-value">{confidence_label}</div>
            </div>
            """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Prediction error: {e}")
        st.info("Check if model features match input columns exactly.")

else:
    st.markdown("""
    <div class="card" style="text-align:center; padding:48px 24px;">
        <div style="font-size:34px; margin-bottom:8px;">🛰️</div>
        <h3 style="margin-bottom:6px;">Awaiting transaction data</h3>
        <p style="color:var(--text-muted); font-size:14px; max-width:420px; margin:0 auto;">
            Fill in the transaction details in the sidebar and click
            <strong>Analyze Transaction</strong> to generate a fraud risk score.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown('<p class="footnote">SENTRY · ML-based transaction risk engine · for internal review purposes only</p>', unsafe_allow_html=True)