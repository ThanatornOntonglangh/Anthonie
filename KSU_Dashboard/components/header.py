import streamlit as st

# =====================================
# Header Component
# =====================================

def show_header():

    st.markdown(
        """
        <div class="top-header">
            <div class="header-title">
                🎓 KSU Dashboard
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )