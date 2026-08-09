import streamlit as st

from components.filters import (
    faculty_filter,
    get_faculty_list
)


def show_filter_panel(
    original_df,
    major_options
):

    st.markdown(
        "## 🎯 ตัวกรองข้อมูล"
    )

    selected_major = st.selectbox(
        "🎓 เลือกสาขา",
        major_options,
        key="major_selectbox"
    )

    faculty_list = get_faculty_list(
        original_df
    )

    selected_faculty = st.selectbox(
        "🏫 เลือกคณะ",
        faculty_list,
        key="faculty_selectbox"
    )

    round_list = [
        "ทั้งหมด"
    ]

    if "รอบ" in original_df.columns:

        rounds = (

            original_df["รอบ"]

            .dropna()

            .astype(str)

            .unique()

            .tolist()
        )

        rounds.sort()

        round_list.extend(
            rounds
        )

    selected_round = st.selectbox(

        "📋 เลือกรอบสมัคร",

        round_list,

        key="round_selectbox"
    )

    filtered_df = original_df.copy()

    if selected_major != "ภาพรวม":

        filtered_df = filtered_df[

            filtered_df["หลักสูตร"]

            .astype(str)

            .str.contains(
                selected_major,
                na=False,
                regex=False
            )
        ]

    st.info(
        f"สาขาที่เลือก: {selected_major}"
    )

    st.divider()

    filtered_df = faculty_filter(
        filtered_df,
        selected_faculty
    )

    if (

        selected_round != "ทั้งหมด"

        and

        "รอบ" in filtered_df.columns
    ):

        filtered_df = filtered_df[

            filtered_df["รอบ"]

            .astype(str)

            == selected_round
        ]

    return (
        filtered_df,
        selected_major
    )