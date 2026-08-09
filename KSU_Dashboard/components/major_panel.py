import streamlit as st

from components.theme import MAJOR_COLORS


def show_major_panel(
    major_options,
    selected_major
):

    st.markdown(
        "## 📚 รายชื่อสาขา"
    )

    for major in major_options:

        if major == "ภาพรวม":

            continue

        color = MAJOR_COLORS.get(
            major,
            "#1E88E5"
        )

        if major == selected_major:

            bg_color = color
            text_color = "white"

        else:

            bg_color = "white"
            text_color = "#1E1E1E"

        card_html = f"""
<div style="
    background-color:{bg_color};
    color:{text_color};
    padding:12px;
    border-radius:12px;
    margin-bottom:10px;
    border-left:6px solid {color};
    box-shadow:0 2px 5px rgba(0,0,0,0.05);
    font-weight:600;
">
    {major}
</div>
"""

        st.markdown(
            card_html,
            unsafe_allow_html=True
        )