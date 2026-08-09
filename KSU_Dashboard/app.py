import os
import streamlit as st

from components.sidebar import show_sidebar
from components.header import show_header
from components.kpi import show_kpi
from components.filter_panel import show_filter_panel

from components.dashboard import (
    show_dashboard
)

from components.major_panel import (
    show_major_panel
)

from components.theme import (
    MAJOR_COLORS
)

from utils.file_reader import load_file


def load_css():

    with open(
        "styles/main.css",
        encoding="utf-8"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


st.set_page_config(

    page_title="KSU Dashboard",

    layout="wide"
)

load_css()

show_sidebar()

show_header()

default_file = (
    "data/export-อ่านได้อย่างเดียว-ปีการศึกษา2569.xlsx"
)

uploaded_file = st.file_uploader(

    "📂 อัปโหลดไฟล์ Excel หรือ CSV",

    type=[
        "xlsx",
        "xls",
        "csv"
    ]
)

df = None

try:

    if uploaded_file is not None:

        df = load_file(
            uploaded_file
        )

    elif os.path.exists(
        default_file
    ):

        df = load_file(
            default_file
        )

    if df is not None:

        original_df = df.copy()
    

except Exception as e:

    st.error(
        f"❌ โหลดไฟล์ไม่สำเร็จ: {e}"
    )

if df is not None:

    try:

        major_options = [
            "ภาพรวม"
        ]

        if "หลักสูตร" in original_df.columns:

            majors = (

                original_df["หลักสูตร"]

                .dropna()

                .astype(str)  

                .unique()

                .tolist()
            )

            majors.sort()

            major_options.extend(
                majors
            )

        left_col, right_col = st.columns(
            [3, 1]
        )

        with right_col:

            df, selected_major = (

                show_filter_panel(

                    original_df,

                    major_options
                )
            )

        theme_color = MAJOR_COLORS.get(

            selected_major,

            "#1E88E5"
        )

        with left_col:
            
            show_kpi(df)
            
            st.divider()

            show_dashboard(

                df,

                theme_color
            )

            st.divider()

            st.subheader(
                "📄 ข้อมูลดิบจากไฟล์"
            )

            st.dataframe(

                df,

                width="stretch",

                height=500
            )
        
        with right_col:
            
            show_major_panel(
                
                major_options,
                
                selected_major
            )

    except Exception as e:

        st.error(
            f"❌ เกิดข้อผิดพลาด: {e}"
        )

else:

    st.warning(
        "⚠️ ไม่พบไฟล์ข้อมูลในโฟลเดอร์ data/"
    )