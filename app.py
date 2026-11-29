
import streamlit as st
import joblib
import re

# ==============================
# PAGE CONFIGURATION
# ==============================
st.set_page_config(
    page_title="TruthShield AI",
    page_icon="🛡️",
    layout="wide"
)

# ==============================
# PROFESSIONAL CYBER GLASS UI
# ==============================
st.markdown("""
<style>
/* SIMPLE BLACK & WHITE THEME */

.stApp {
    background-color: #000000 !important;
    color: #FFFFFF !important;
}

.stApp p,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp span,
.stApp label,
.stApp li,
.stMarkdown,
.stMarkdown p {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] {
    background-color: #000000 !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #000000 !important;
    color: #FFFFFF !important;
    border: 1px solid #FFFFFF !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #FFFFFF !important;
}
/* NAVIGATION SELECTED TEXT */
[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #000000 !important;
}

/* DETECTION CATEGORY TEXT */
[data-testid="stAppViewContainer"] div[style*="background-color"] {
    color: #000000 !important;
}

[data-testid="stAppViewContainer"] div[style*="background-color"] p,
[data-testid="stAppViewContainer"] div[style*="background-color"] span {
    color: #000000 !important;
}

/* ANALYSIS OUTPUT ALERTS */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #000000 !important;
}

/* RISK ASSESSMENT */
[data-testid="stMetric"] label,
[data-testid="stMetric"] div {
    color: #FFFFFF !important;
}

/* REPORT TEXT */
[data-testid="stCode"] pre,
[data-testid="stCode"] code {
    color: #000000 !important;
}
/* NAVIGATION DROPDOWN FIX */

[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #000000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #000000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Selected option text */
[data-testid="stSidebar"] [role="combobox"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)
# ==============================
# LOAD MACHINE LEARNING MODEL
# ==============================
@st.cache_resource
def load_model():
    return joblib.load("truthshield_model.pkl")

model = load_model()

# ==============================
# SUSPICIOUS INDICATOR DETECTION
# ==============================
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

    # KEYWORD CHECKS
    for category, words in checks.items():

        found = [word for word in words if word in text_lower]

        if found:
            indicators.append({
                "category": category,
                "words": found
            })

    # ==============================
    # URL DETECTION
    # ==============================
    urls = re.findall(
        r'https?://\S+|www\.\S+',
        text,
        re.IGNORECASE
    )

    if urls:

        suspicious_link_found = False

        suspicious_patterns = [
            "bit.ly",
            "tinyurl",
            "shorturl",
            "t.co",
            "is.gd",
            "cutt.ly",
            "login",
            "verify",
            "claim",
            "free"
        ]

        for url in urls:

            if any(pattern in url.lower() for pattern in suspicious_patterns):
                suspicious_link_found = True

        if suspicious_link_found:

            indicators.append({
                "category": "Link Risk",
                "words": ["Suspicious link pattern detected"]
            })

        else:

            indicators.append({
                "category": "Links",
                "words": ["Link detected - verify before opening"]
            })

    # ==============================
    # PHONE NUMBER DETECTION
    # ==============================
    phone_numbers = re.findall(
        r'\b(?:\+?\d{1,3}[- ]?)?\d{10}\b',
        text
    )

    if phone_numbers:

        indicators.append({
            "category": "Phone Numbers",
            "words": ["Phone number detected"]
        })

    # ==============================
    # SENSITIVE INFORMATION CHECK
    # ==============================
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


# ==============================
# SIDEBAR NAVIGATION
# ==============================
st.sidebar.title("🛡️ TruthShield AI")
st.sidebar.caption("AI Fake News & Scam Detector")
st.sidebar.divider()

page = st.sidebar.selectbox(
    "Navigation",
    ["Dashboard", "Analyze Text", "About Project"]
)


# ==============================
# DASHBOARD PAGE
# ==============================
if page == "Dashboard":

    st.title("🛡️ TruthShield AI")

    st.subheader("AI Fake News & Scam Detection System")

    st.write(
        "An intelligent security platform designed to analyze text, "
        "identify suspicious patterns, and help users recognize "
        "potential scams and misleading information."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Detection System", "ACTIVE 🟢")
    col2.metric("AI Engine", "ML Model")
    col3.metric("Categories", "3")

    st.subheader("Detection Categories")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.error("🚨 Scam")
        st.write("Identifies scam-like messages.")

    with c2:
        st.info("📰 News-like")
        st.write("Classifies text resembling news.")

    with c3:
        st.success("✅ Normal")
        st.write("Identifies ordinary messages.")

    st.divider()

    st.info("Select Analyze Text from the sidebar to begin.")


# ==============================
# ANALYZE TEXT PAGE
# ==============================
elif page == "Analyze Text":

    st.title("🛡️ Intelligence Scanner")

    st.markdown(
        """
        <div style="color:#A9BCD4; font-size:16px; margin-bottom:10px;">
            Analyze suspicious messages, detect warning signs, and evaluate
            text using our experimental AI security engine.
        </div>
        """,
        unsafe_allow_html=True
    )

    text = st.text_area(
        "Message Input",
        placeholder="Paste text here...",
        height=220
    )

    if st.button("🔍 Analyze Text", use_container_width=True):

        if not text.strip():

            st.warning("Please enter text first.")

        else:

            # ML PREDICTION
            prediction = model.predict([text])[0]

            # CONFIDENCE SCORE
            probabilities = model.predict_proba([text])[0]
            confidence = max(probabilities) * 100

            # INDICATORS
            indicators = check_indicators(text)

            categories = [
                item["category"] for item in indicators
            ]

            # ==============================
            # RISK ASSESSMENT
            # ==============================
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

            # ==============================
            # ANALYSIS REPORT
            # ==============================
            st.divider()
            st.subheader("📊 Analysis Report")

            if prediction == "Scam":

                st.error("🚨 Scam-like Text Detected")

            elif prediction == "News-like":

                st.info("📰 News-like Text Detected")

            else:

                st.success("✅ Normal Text Detected")

            col1, col2 = st.columns(2)

            col1.metric("AI Prediction", str(prediction))

            col2.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

            # ==============================
            # COPY ANALYSIS REPORT
            # ==============================
            st.subheader("📋 Copy Analysis Report")

            report_text = (
                "TRUTHSHIELD AI - ANALYSIS REPORT\n"
                f"AI Prediction: {prediction}\n"
                f"Model Confidence: {confidence:.2f}%\n"
                f"Risk Level: {risk_level}\n"
                "\nNote: This is an experimental AI analysis. "
                "Always verify suspicious messages independently."
            )

            st.code(report_text, language=None)

            # ==============================
            # DOWNLOAD REPORT
            # ==============================
            st.download_button(
                label="📥 Download Analysis Report",
                data=report_text,
                file_name="TruthShield_Analysis_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

            st.progress(int(confidence))

            # ==============================
            # RISK LEVEL
            # ==============================
            st.subheader("🛡️ Risk Assessment")

            if risk_level == "HIGH":

                st.error("🔴 HIGH RISK")

            elif risk_level == "MEDIUM":

                st.warning("🟠 MEDIUM RISK")

            else:

                st.success("🟢 LOW RISK")

            # ==============================
            # RISK SUMMARY
            # ==============================
            st.subheader("📝 Risk Summary")

            if risk_level == "HIGH":

                st.write(
                    "This message contains potentially risky "
                    "patterns or sensitive information requests. "
                    "Verify it through an official source."
                )

            elif risk_level == "MEDIUM":

                st.write(
                    "This message contains some suspicious "
                    "patterns. Review its claims carefully."
                )

            else:

                st.write(
                    "No major warning signals were detected "
                    "by the current rules. This does not "
                    "guarantee the message is safe."
                )

            # ==============================
            # SUSPICIOUS INDICATORS
            # ==============================
            st.subheader("🔎 Suspicious Indicators")

            if indicators:

                for item in indicators:

                    st.warning(
                        f"⚠️ {item['category']}: "
                        f"{', '.join(item['words'])}"
                    )

            else:

                st.success("No suspicious indicators found.")

            # ==============================
            # DISCLAIMER
            # ==============================
            st.divider()

            st.warning(
                "⚠️ This model is experimental. "
                "Always verify important messages through "
                "official sources."
            )


# ==============================
# ABOUT PROJECT PAGE
# ==============================
elif page == "About Project":

    st.title("ℹ️ About TruthShield AI")

    st.write(
        "TruthShield AI is an experimental AI-based project "
        "designed to analyze text and identify possible scam "
        "messages and news-like content."
    )

    st.subheader("⚙️ Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Machine Learning
    - Scikit-learn
    - TF-IDF
    - Logistic Regression
    """)

    st.subheader("🔍 Detection Features")

    st.write("""
    - Scam text classification
    - News-like text classification
    - Normal text classification
    - Suspicious keyword detection
    - URL pattern detection
    - Phone number detection
    - Sensitive information request detection
    - Risk level assessment
    - Risk summary
    """)

    st.divider()

    st.caption(
        "TruthShield AI | Educational & Experimental Project"
    )
