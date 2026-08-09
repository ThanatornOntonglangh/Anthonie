import streamlit as st

# =====================================
# Sidebar Component
# =====================================

def show_sidebar():

    # =====================================
    # Logo
    # =====================================

    st.sidebar.markdown(
        """
        <div style='text-align:center;'>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.image(
        "assets/logo.png",
        width=100
    )

    st.sidebar.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")

    # =====================================
    # Title
    # =====================================

    st.sidebar.markdown(
        """
        <h2 style='color:#356AC3;'>
            KSU Dashboard
        </h2>
        """,
        unsafe_allow_html=True
    )

    # =====================================
    # Menu
    # =====================================

    menu = st.sidebar.radio(
        "เมนู",
        [
            "Dashboard",
            "ChatBot",
            "UserInfo"
        ]
    )

    return menu