
import streamlit as st
from database import register_user, login_user

def auth_page():

    st.markdown("""
    <style>

    /* ===== CYBER BACKGROUND ===== */
    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(0,140,255,0.18), transparent 35%),
            radial-gradient(circle at 85% 80%, rgba(100,0,255,0.16), transparent 35%),
            linear-gradient(135deg, #030712, #071426, #020617);
        color: #EAF6FF;
    }

    /* ===== REMOVE CONTENT WIDTH LIMIT ===== */
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        padding: 0 !important;
    }

    /* ===== FULL SCREEN CENTER ===== */
    [data-testid="stMain"] {
        min-height: 100vh;
    }

    /* ===== CENTER LOGIN CARD ===== */
    .login-card {
        background: rgba(10, 22, 42, 0.58);
        backdrop-filter: blur(25px);
        -webkit-backdrop-filter: blur(25px);
        border: 1px solid rgba(0, 220, 255, 0.25);
        border-radius: 24px;
        padding: 30px;
        box-shadow:
            0 0 30px rgba(0, 180, 255, 0.10),
            inset 0 0 25px rgba(0, 180, 255, 0.04);
    }

    /* ===== LOGIN TITLE ===== */
    .login-heading {
        text-align: center;
        font-size: 30px;
        font-weight: 800;
        color: #55E8FF;
        letter-spacing: 2px;
        text-shadow: 0 0 18px rgba(0, 200, 255, 0.35);
    }

    .login-subheading {
        text-align: center;
        color: #9FB8D8;
        font-size: 13px;
        margin-bottom: 25px;
    }

    /* ===== INPUTS ===== */
    .stTextInput input {
        background: rgba(3, 12, 28, 0.75) !important;
        border: 1px solid rgba(0, 200, 255, 0.25) !important;
        border-radius: 12px !important;
        color: #FFFFFF !important;
        height: 48px;
    }

    .stTextInput input:focus {
        border-color: #00DFFF !important;
        box-shadow: 0 0 12px rgba(0, 220, 255, 0.2) !important;
    }

    /* ===== BUTTONS ===== */
    .stButton button,
    .stFormSubmitButton button {
        border-radius: 12px !important;
        height: 48px !important;
        background: linear-gradient(90deg, #007BFF, #00DFFF) !important;
        color: white !important;
        border: none !important;
        font-weight: 700 !important;
        transition: 0.3s ease;
    }

    .stButton button:hover,
    .stFormSubmitButton button:hover {
        box-shadow: 0 0 20px rgba(0, 210, 255, 0.4);
        border: 1px solid #55E8FF !important;
    }

    /* ===== TABS ===== */
    [data-baseweb="tab-list"] {
        gap: 10px;
    }

    [data-baseweb="tab"] {
        color: #9DBBDD !important;
    }

    [aria-selected="true"] {
        color: #00DFFF !important;
    }

    /* ===== FORM GLASS ===== */
    [data-testid="stForm"] {
        background: rgba(0, 10, 25, 0.35);
        border: 1px solid rgba(0, 200, 255, 0.12);
        border-radius: 16px;
        padding: 18px;
    }

    /* ===== LABELS ===== */
    label {
        color: #C5DDF5 !important;
    }

    /* ===== HEADER ===== */
    header {
        background: transparent !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # ===== CENTER SCREEN =====
    st.markdown("""
    <div style="
        position:fixed;
        inset:0;
        pointer-events:none;
        background:
        radial-gradient(circle at center,
        rgba(0,180,255,0.07),
        transparent 65%);
        z-index:0;">
    </div>
    """, unsafe_allow_html=True)

    # Center columns
    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("""
        <div class="login-heading">🛡 TruthShield AI</div>
        <div class="login-subheading">
        AI-powered protection against fake news and digital scams
        </div>
        """, unsafe_allow_html=True)

        login_tab, register_tab = st.tabs(
            ["Sign in", "Create account"]
        )

        # ===== LOGIN =====
        with login_tab:

            with st.form("login_form"):

                username = st.text_input(
                    "Username",
                    placeholder="Enter your username"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login_btn = st.form_submit_button(
                    "Sign in",
                    use_container_width=True
                )

                if login_btn:

                    success, role = login_user(username, password)

                    if success:

                        st.session_state["authenticated"] = True
                        st.session_state["username"] = username
                        st.session_state["role"] = role

                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid username or password.")

        # ===== REGISTER =====
        with register_tab:

            st.subheader("Create account")

            with st.form("register_form"):

                new_username = st.text_input(
                    "Username",
                    placeholder="Choose a username"
                )

                new_password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    placeholder="Re-enter password"
                )

                register_btn = st.form_submit_button(
                    "Create account",
                    use_container_width=True
                )

                if register_btn:

                    if len(new_username.strip()) < 3:
                        st.warning(
                            "Username must contain at least 3 characters."
                        )

                    elif len(new_password) < 8:
                        st.warning(
                            "Password must contain at least 8 characters."
                        )

                    elif new_password != confirm_password:
                        st.error("Passwords do not match.")

                    else:

                        success, message = register_user(
                            new_username,
                            new_password
                        )

                        if success:
                            st.success(message)
                        else:
                            st.error(message)
