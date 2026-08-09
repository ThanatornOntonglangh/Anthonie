import streamlit as st

# =====================================
# DATA TABLE
# =====================================

def show_data_table(df):

    st.markdown(
        "## 📄 ข้อมูลผู้สมัคร"
    )

    important_columns = []

    for col in [

        "ชื่อ",
        "นามสกุล",
        "หลักสูตร",
        "คณะ",
        "รอบ",
        "ระดับ"

    ]:

        if col in df.columns:

            important_columns.append(col)

    if len(important_columns) == 0:

        important_columns = df.columns[:8]

    st.dataframe(

        df[important_columns],

        width="stretch",

        height=500
    )