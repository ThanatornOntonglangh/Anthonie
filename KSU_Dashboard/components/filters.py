import streamlit as st

def get_faculty_list(df):

    if "คณะ" not in df.columns:
        return ["ทั้งหมด"]

    faculty_list = (
        df["คณะ"]
        .dropna()
        .unique()
        .tolist()
    )

    faculty_list.sort()
    faculty_list.insert(0, "ทั้งหมด")

    return faculty_list


def faculty_filter(df, selected_faculty):

    if "คณะ" not in df.columns:
        return df

    if selected_faculty == "ทั้งหมด":
        return df

    return df[
        df["คณะ"] == selected_faculty
    ]