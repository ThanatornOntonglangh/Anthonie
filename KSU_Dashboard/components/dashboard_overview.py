import streamlit as st

from components.charts import (
    show_bar_chart,
    show_level_chart,
    show_round_chart
)


def show_dashboard_overview(
    df,
    theme_color
):

    chart_left, chart_right = st.columns(
        [1.7, 1]
    )

    with chart_left:

        show_bar_chart(
            df,
            theme_color
        )

    with chart_right:

        show_level_chart(
            df,
            theme_color
        )

    st.divider()

    st.markdown(
        "## 📋 จำนวนผู้สมัครแต่ละรอบ"
    )

    show_round_chart(
        df,
        theme_color
    )