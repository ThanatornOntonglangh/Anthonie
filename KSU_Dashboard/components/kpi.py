import streamlit as st


def show_kpi(df):

    if df.empty:

        st.warning(
            "ไม่พบข้อมูลสำหรับการแสดง KPI"
        )

        return

    total_students = len(df)

    top_faculty = "-"
    top_round = "-"

    if (
        "คณะ" in df.columns
        and not df["คณะ"].dropna().empty
    ):

        top_faculty = (
            df["คณะ"]
            .value_counts()
            .idxmax()
        )

    if (
        "รอบ" in df.columns
        and not df["รอบ"].dropna().empty
    ):

        top_round = (
            df["รอบ"]
            .value_counts()
            .idxmax()
        )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
f"""
<div class="kpi-card">

<div class="kpi-title">
👨‍🎓 ผู้สมัครทั้งหมด
</div>

<div class="kpi-value">
{total_students}
</div>

</div>
""",
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
f"""
<div class="kpi-card">

<div class="kpi-title">
🏫 คณะยอดนิยม
</div>

<div class="kpi-value-small">
{top_faculty}
</div>

</div>
""",
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
f"""
<div class="kpi-card">

<div class="kpi-title">
📌 รอบยอดนิยม
</div>

<div class="kpi-value-small">
{top_round}
</div>

</div>
""",
            unsafe_allow_html=True
        )