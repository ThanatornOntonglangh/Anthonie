import streamlit as st

from components.dashboard_overview import (
    show_dashboard_overview
)

from components.dashboard_geo import (
    show_dashboard_geo
)



def show_dashboard(
    df,
    theme_color
):

    st.markdown(
        "## 📊 Dashboard Analytics"
    )

    dashboard_page = st.segmented_control(

        "Dashboard View",

        options=[
            "overview",
            "geo"
        ],

        default="overview",

        label_visibility="collapsed"
    )

    if dashboard_page == "overview":

        show_dashboard_overview(
            df,
            theme_color
        )

    elif dashboard_page == "geo":

        show_dashboard_geo(
            df,
            theme_color
        )