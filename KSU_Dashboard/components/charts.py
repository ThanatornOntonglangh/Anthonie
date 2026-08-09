import streamlit as st
import plotly.express as px


# =====================================
# BAR CHART
# =====================================

def show_bar_chart(df, theme_color):

    if "หลักสูตร" not in df.columns:

        st.warning("ไม่พบ Column หลักสูตร")

        return

    major_count = (

        df["หลักสูตร"]

        .value_counts()

        .reset_index()
    )

    major_count.columns = [

        "หลักสูตร",

        "จำนวนผู้สมัคร"
    ]

    fig = px.bar(

        major_count,

        x="หลักสูตร",

        y="จำนวนผู้สมัคร",

        text_auto=True,

        color_discrete_sequence=[theme_color]
    )

    fig.update_layout(

        plot_bgcolor="white",

        paper_bgcolor="white",

        height=450,

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        xaxis=dict(
            title="สาขา",
            showgrid=False
        ),

        yaxis=dict(
            title="จำนวนผู้สมัคร",
            gridcolor="#E5E7EB"
        )
    )

    st.plotly_chart(

        fig,

        width="stretch",

        config={
            "displayModeBar": False
        }
    )


# =====================================
# LEVEL CHART
# =====================================

def show_level_chart(df, theme_color):

    if "ระดับ" not in df.columns:

        st.warning("ไม่พบ Column ระดับ")

        return

    level_count = (

        df["ระดับ"]

        .value_counts()

        .reset_index()
    )

    level_count.columns = [

        "ระดับ",

        "จำนวน"
    ]

    fig = px.pie(

        level_count,

        names="ระดับ",

        values="จำนวน",

        hole=0.55,

        color_discrete_sequence=[

            theme_color,

            "#90CAF9",

            "#E3F2FD"
        ]
    )

    fig.update_layout(

        paper_bgcolor="white",

        height=420,

        margin=dict(
            l=10,
            r=10,
            t=40,
            b=10
        ),

        showlegend=True
    )

    st.plotly_chart(

        fig,

        width="stretch",

        config={
            "displayModeBar": False
        }
    )


# =====================================
# ROUND CHART
# =====================================

def show_round_chart(df, theme_color):

    if "รอบ" not in df.columns:

        st.warning("ไม่พบ Column รอบ")

        return

    round_count = (

        df["รอบ"]

        .value_counts()

        .reset_index()
    )

    round_count.columns = [

        "รอบ",

        "จำนวน"
    ]

    fig = px.bar(

        round_count,

        x="รอบ",

        y="จำนวน",

        text_auto=True,

        color_discrete_sequence=[theme_color]
    )

    fig.update_layout(

        plot_bgcolor="white",

        paper_bgcolor="white",

        height=450,

        margin=dict(
            l=20,
            r=20,
            t=40,
            b=20
        ),

        xaxis=dict(
            showgrid=False
        ),

        yaxis=dict(
            gridcolor="#E5E7EB"
        )
    )

    st.plotly_chart(

        fig,

        width="stretch",

        config={
            "displayModeBar": False
        }
    )