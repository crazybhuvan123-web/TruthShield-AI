
import streamlit as st
import pandas as pd
from database import get_connection


def admin_dashboard():
    st.title("🛡️ Admin Dashboard")
    st.caption("TruthShield AI - User Management & Monitoring")

    conn = get_connection()

    users = pd.read_sql_query("""
        SELECT id, username, role, created_at
        FROM users
        ORDER BY id DESC
    """, conn)

    activity = pd.read_sql_query("""
        SELECT username, login_time, status
        FROM login_activity
        ORDER BY id DESC
    """, conn)

    conn.close()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Registered Users", len(users))

    with col2:
        st.metric("Total Login Attempts", len(activity))

    st.divider()

    st.subheader("👥 Registered Users")

    if not users.empty:
        st.dataframe(users, use_container_width=True, hide_index=True)
    else:
        st.info("No registered users yet.")

    st.divider()

    st.subheader("🔐 Login Activity")

    if not activity.empty:
        st.dataframe(activity, use_container_width=True, hide_index=True)
    else:
        st.info("No login activity available.")
