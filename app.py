import streamlit as st
import joblib
import re

# LOGIN INTEGRATION
from auth import auth_page
from database import init_db

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="TruthShield AI",
    page_icon="🛡️",
    layout="wide"
)

# ==========================================
# DATABASE INITIALIZATION
# ==========================================
init_db()

# ==========================================
# LOGIN / AUTHENTICATION
# ==========================================
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    auth_page()
    st.stop()

# ==========================================
# THEMES
# ==========================================
THEMES = {
    "1 - Cyber Glass": {
        "bg": "#0B1120",
        "sidebar": "#0F172A",
        "card": "#111B2E",
        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "accent": "#3B82F6",
        "border": "#263550",
        "input": "#111827"
    },
    "2 - White Professional": {
        "bg": "#F1F5F9",
        "sidebar": "#FFFFFF",
        "card": "#FFFFFF",
        "text": "#0F172A",
        "muted": "#64748B",
        "accent": "#2563EB",
        "border": "#DCE3EC",
        "input": "#FFFFFF"
    },
    "3 - Cyber Red": {
        "bg": "#090909",
        "sidebar": "#111111",
        "card": "#181818",
        "text": "#F8FAFC",
        "muted": "#A1A1AA",
        "accent": "#EF4444",
        "border": "#3A2020",
        "input": "#151515"
    },
    "4 - AI Futuristic": {
        "bg": "#0D0820",
        "sidebar": "#160D2B",
        "card": "#1B1235",
        "text": "#F5F3FF",
        "muted": "#B4A7D6",
        "accent": "#A855F7",
        "border": "#39275A",
        "input": "#1B1235"
    }
}

# ==========================================
# SIDEBAR
# ==========================================
st.sidebar.markdown("""
<div style="padding:8px 0 15px 0;">
    <div style="font-size:32px;">🛡️</div>
    <div style="font-size:24px;font-weight:800;">
        TruthShield AI
    </div>
    <div style="font-size:11px;letter-spacing:2px;">
        AI SECURITY INTELLIGENCE
    </div>
</div>
""", unsafe_allow_html=True)

theme_name = st.sidebar.selectbox(
    "🎨 SELECT UI THEME",
    list(THEMES.keys())
)

theme = THEMES[theme_name]

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Analyze Text", "About Project"]
)

# ==========================================
# LOGOUT
# ==========================================
st.sidebar.divider()

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state["authenticated"] = False

    st.session_state.pop("username", None)
    st.session_state.pop("role", None)

    st.rerun()

# ==========================================
# ENGINE STATUS
# ==========================================
st.sidebar.markdown("""
<div style="padding:12px;border-radius:12px;
background:rgba(100,100,100,0.08);">
    <small>ENGINE STATUS</small>
    <h4 style="margin:5px 0;">🟢 SYSTEM ONLINE</h4>
    <small>AI Classification Engine</small>
</div>
""", unsafe_allow_html=True)

# ==========================================
# DYNAMIC CSS
# ==========================================
st.markdown(f"""
<style>

.stApp {{
    background-color: {theme['bg']} !important;
    color: {theme['text']} !important;
    font-family: Arial, sans-serif;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}}

[data-testid="stSidebar"] {{
    background-color: {theme['sidebar']} !important;
    border-right: 1px solid {theme['border']};
}}

[data-testid="stSidebar"] * {{
    color: {theme['text']} !important;
}}

h1, h2, h3, h4 {{
    color: {theme['text']} !important;
}}

p, label, li {{
    color: {theme['text']};
}}

[data-testid="stMetric"] {{
    background: {theme['card']};
    border: 1px solid {theme['border']};
    border-radius: 14px;
    padding: 18px;
}}

[data-testid="stMetricLabel"] {{
    color: {theme['muted']} !important;
}}

[data-testid="stMetricValue"] {{
    color: {theme['text']} !important;
}}

.stTextArea textarea {{
    background-color: {theme['input']} !important;
    color: {theme['text']} !important;
    border: 1px solid {theme['border']} !important;
    border-radius: 12px !important;
}}

.stTextArea textarea::placeholder {{
    color: {theme['muted']} !important;
}}

[data-baseweb="select"] {{
    background-color: {theme['card']} !important;
}}

.stButton button {{
    background: {theme['accent']} !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    height: 48px !important;
    font-weight: 700 !important;
    transition: 0.2s;
}}

.stButton button:hover {{
    filter: brightness(1.15);
    box-shadow: 0 0 18px {theme['accent']}55;
}}

.stDownloadButton button {{
    background: {theme['card']} !important;
    color: {theme['text']} !important;
    border: 1px solid {theme['border']} !important;
    border-radius: 10px !important;
}}

hr {{
    border-color: {theme['border']} !important;
}}

.cyber-card {{
    background: {theme['card']};
    border: 1px solid {theme['border']};
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
    transition: 0.25s;
}}

.cyber-card:hover {{
    border-color: {theme['accent']};
    box-shadow: 0 0 20px {theme['accent']}22;
}}

.hero-box {{
    background: linear-gradient(
        135deg,
        {theme['card']},
        {theme['bg']}
    );
    border: 1px solid {theme['border']};
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
}}

.hero-sub {{
    color: {theme['muted']} !important;
    font-size: 15px;
    line-height: 1.8;
}}

.card-label {{
    color: {theme['muted']};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}}

.card-value {{
    color: {theme['text']};
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}}

.card-description {{
    color: {theme['muted']};
    font-size: 13px;
    margin-top: 8px;
}}

.status-pill {{
    display: inline-block;
    background: {theme['accent']}20;
    border: 1px solid {theme['accent']}55;
    color: {theme['accent']};
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}}

.scan-box {{
    background: {theme['card']};
    border: 1px solid {theme['border']};
    border-radius: 15px;
    padding: 20px;
}}

.scan-line {{
    height: 3px;
    width: 100%;
    background: linear-gradient(
        90deg,
        transparent,
        {theme['accent']},
        transparent
    );
    animation: scan 2s infinite;
}}

@keyframes scan {{
    0% {{opacity: 0.3;}}
    50% {{opacity: 1;}}
    100% {{opacity: 0.3;}}
}}

.footer {{
    text-align: center;
    color: {theme['muted']};
    padding: 25px;
    border-top: 1px solid {theme['border']};
    margin-top: 30px;
    font-size: 12px;
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD MODEL
# ==========================================
@st.cache_resource
def load_model():
    return joblib.load("truthshield_model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

# ==========================================
# INDICATOR DETECTION
# ==========================================
def check_indicators(text):

    indicators = []
    text_lower = text.lower()

    checks = {
        "Urgency": [
            "urgent", "immediately", "act now",
            "within 24 hours", "limited time",
            "hurry", "today only"
        ],
        "Reward Claims": [
            "lottery", "prize", "free money",
            "winner", "reward", "claim",
            "won a prize"
        ],
        "Account Security": [
            "otp", "password", "verify account",
            "account blocked", "verification",
            "login details"
        ],
        "Money Requests": [
            "processing fee", "send money",
            "payment", "bank details",
            "transfer", "pay now"
        ]
    }

    for category, words in checks.items():
        found = [word for word in words if word in text_lower]

        if found:
            indicators.append({
                "category": category,
                "words": found
            })

    # URL DETECTION
    urls = re.findall(
        r'https?://\S+|www\.\S+',
        text,
        re.IGNORECASE
    )

    if urls:

        suspicious_patterns = [
            "bit.ly", "tinyurl", "shorturl",
            "t.co", "is.gd", "cutt.ly",
            "login", "verify", "claim", "free"
        ]

        suspicious = any(
            any(pattern in url.lower()
                for pattern in suspicious_patterns)
            for url in urls
        )

        indicators.append({
            "category": "Link Risk" if suspicious else "Links",
            "words": [
                "Suspicious link pattern detected"
                if suspicious
                else "Link detected - verify before opening"
            ]
        })

    # PHONE DETECTION
    phone_numbers = re.findall(
        r'\b(?:\+?\d{1,3}[- ]?)?\d{10}\b',
        text
    )

    if phone_numbers:
        indicators.append({
            "category": "Phone Numbers",
            "words": ["Phone number detected"]
        })

    # SENSITIVE INFORMATION
    sensitive_keywords = [
        "share your otp",
        "send otp",
        "enter your otp",
        "share password",
        "send password",
        "bank account details",
        "card details",
        "cvv",
        "pin number",
        "security code"
    ]

    found_sensitive = [
        word for word in sensitive_keywords
        if word in text_lower
    ]

    if found_sensitive:
        indicators.append({
            "category": "Sensitive Information Request",
            "words": found_sensitive
        })

    return indicators

# ==========================================
# REUSABLE CARD
# ==========================================
def create_card(label, value, description):
    st.markdown(f"""
    <div class="cyber-card">
        <div class="card-label">{label}</div>
        <div class="card-value">{value}</div>
        <div class="card-description">{description}</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# DASHBOARD
# ==========================================
if page == "Dashboard":

    st.markdown("""
    <div class="hero-box">
        <div class="status-pill">● SYSTEM OPERATIONAL</div>
        <h1 style="font-size:35px;margin-top:18px;">
            TruthShield AI Dashboard
        </h1>
        <div class="hero-sub">
            AI-powered text classification and suspicious message
            analysis platform.
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        create_card(
            "SYSTEM STATUS",
            "🟢 ACTIVE",
            "Detection engine operational"
        )

    with c2:
        create_card(
            "AI ENGINE",
            "ML MODEL",
            "Machine learning classification"
        )

    with c3:
        create_card(
            "CLASSIFICATION",
            "03 TYPES",
            "Scam · News-like · Normal"
        )

    st.markdown("## Detection Modules")

    c1, c2, c3 = st.columns(3)

    with c1:
        create_card(
            "SCAM DETECTION",
            "🚨 Scam",
            "Detects scam-like messages and suspicious patterns."
        )

    with c2:
        create_card(
            "NEWS ANALYSIS",
            "📰 News-like",
            "Identifies text resembling news content."
        )

    with c3:
        create_card(
            "TEXT CLASSIFIER",
            "✅ Normal",
            "Classifies ordinary text using the ML model."
        )

    st.markdown("## Security Scanner")

    st.markdown("""
    <div class="scan-box">
        <h4>SCANNER READY</h4>
        <p>AI detection engine is ready to analyze text.</p>
        <div class="scan-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.info("Choose Analyze Text from the sidebar to scan a message.")

# ==========================================
# ANALYZE TEXT
# ==========================================
elif page == "Analyze Text":

    st.markdown("""
    <div class="hero-box">
        <div class="status-pill">● AI ENGINE READY</div>
        <h1 style="font-size:32px;margin-top:15px;">
            Intelligence Scanner
        </h1>
        <div class="hero-sub">
            Analyze messages and inspect suspicious indicators.
        </div>
    </div>
    """, unsafe_allow_html=True)

    text = st.text_area(
        "MESSAGE INPUT",
        placeholder="Paste a message to analyze...",
        height=220
    )

    if st.button("🔍 ANALYZE MESSAGE", use_container_width=True):

        if not text.strip():
            st.warning("Please enter text before analysis.")

        else:

            # MODEL PREDICTION
            prediction = model.predict([text])[0]

            # CONFIDENCE
            probabilities = model.predict_proba([text])[0]
            confidence = max(probabilities) * 100

            # INDICATORS
            indicators = check_indicators(text)
            categories = [item["category"] for item in indicators]

            # RISK ASSESSMENT
            if any(category in categories for category in [
                "Money Requests",
                "Account Security",
                "Link Risk",
                "Sensitive Information Request"
            ]):
                risk_level = "HIGH"

            elif len(categories) >= 2:
                risk_level = "MEDIUM"

            else:
                risk_level = "LOW"

            st.divider()
            st.markdown("## 📊 Analysis Results")

            if prediction == "Scam":
                st.error("🚨 SCAM-LIKE TEXT DETECTED")

            elif prediction == "News-like":
                st.info("📰 NEWS-LIKE TEXT DETECTED")

            else:
                st.success("✅ NORMAL TEXT DETECTED")

            c1, c2 = st.columns(2)

            c1.metric("AI Prediction", str(prediction))
            c2.metric("Model Confidence", f"{confidence:.2f}%")

            st.progress(max(0, min(int(confidence), 100)))

            # RISK ASSESSMENT
            st.markdown("## 🛡️ Risk Assessment")

            if risk_level == "HIGH":
                st.error("🔴 HIGH RISK")

            elif risk_level == "MEDIUM":
                st.warning("🟠 MEDIUM RISK")

            else:
                st.success("🟢 LOW RISK")

            # SUMMARY
            st.markdown("## 📝 Risk Summary")

            if risk_level == "HIGH":
                st.write(
                    "This message contains potentially risky patterns "
                    "or sensitive information requests. Verify it "
                    "through an official source."
                )

            elif risk_level == "MEDIUM":
                st.write(
                    "This message contains some suspicious patterns. "
                    "Review its claims carefully."
                )

            else:
                st.write(
                    "No major warning signals were detected. "
                    "This does not guarantee the message is safe."
                )

            # INDICATORS
            st.markdown("## 🔎 Suspicious Indicators")

            if indicators:
                for item in indicators:
                    st.warning(
                        f"⚠️ {item['category']}: "
                        f"{', '.join(item['words'])}"
                    )
            else:
                st.success("No suspicious indicators found.")

            # REPORT
            st.markdown("## 📋 Analysis Report")

            report_text = (
                "TRUTHSHIELD AI - ANALYSIS REPORT\n"
                "================================\n"
                f"AI Prediction: {prediction}\n"
                f"Model Confidence: {confidence:.2f}%\n"
                f"Risk Level: {risk_level}\n"
                f"Indicators Found: {len(indicators)}\n\n"
                "This is an experimental AI analysis. "
                "Verify important messages independently."
            )

            st.code(report_text, language=None)

            st.download_button(
                label="📥 DOWNLOAD REPORT",
                data=report_text,
                file_name="TruthShield_Analysis_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

            st.divider()

            st.warning(
                "⚠️ This is an experimental AI system. "
                "Always verify important messages through official sources."
            )

# ==========================================
# ABOUT PROJECT
# ==========================================
elif page == "About Project":

    st.markdown("""
    <div class="hero-box">
        <div class="status-pill">● PROJECT INFORMATION</div>
        <h1 style="font-size:32px;margin-top:15px;">
            About TruthShield AI
        </h1>
        <div class="hero-sub">
            AI-based scam detection and text classification project.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Project Overview")

    st.markdown("""
    <div class="cyber-card">
        TruthShield AI is an experimental machine learning platform
        designed to classify text, identify suspicious message
        indicators, and help users recognize potential scams.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Technologies Used")

    c1, c2, c3 = st.columns(3)

    with c1:
        create_card("LANGUAGE", "Python", "Programming language")

    with c2:
        create_card("FRAMEWORK", "Streamlit", "Web application framework")

    with c3:
        create_card("AI ENGINE", "ML", "Text classification")

    st.markdown("## Detection Features")

    features = [
        "Scam text classification",
        "News-like classification",
        "Normal text classification",
        "Suspicious keyword detection",
        "URL pattern detection",
        "Phone number detection",
        "Sensitive information request detection",
        "Risk level assessment",
        "Risk summary",
        "Analysis report",
        "Downloadable report"
    ]

    for feature in features:
        st.markdown(f"✔️ {feature}")

# ==========================================
# FOOTER
# ==========================================
st.markdown("""
<div class="footer">
    🛡️ TRUTHSHIELD AI &nbsp; | &nbsp;
    AI SECURITY INTELLIGENCE &nbsp; | &nbsp;
    EDUCATIONAL PROJECT
</div>
""", unsafe_allow_html=True)