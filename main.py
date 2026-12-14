import streamlit as st
from typing import cast # informs the type checker about the type you expect

# This returns the value unchanged. To the type checker this signals that the return value has the designated type, but at runtime we intentionally don’t check anything (we want this to be as fast as possible).
# The "casting" only takes place in the type-checking system, not at runtime.

from converter import convert_length, convert_weight


st.set_page_config(
    page_title="Unit Converter",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.title("Unit Converter")

tab1, tab2, tab3 = st.tabs(["Length", "Weight", "Temperature"])

with tab1:
    with st.form("length", border=False):
        length_input = st.number_input(
            "Enter the length to be converted", value=0.0, min_value=0.0, required=True
        )
        convert_from = st.selectbox(
            "Unit to convert from",
            ("millimeter", "centimeter", "meter", "kilometer"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="from_length_unit",
        )
        convert_to = st.selectbox(
            "Unit to convert to",
            ("millimeter", "centimeter", "meter", "kilometer"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="to_length_unit",
        )

        if submit := st.form_submit_button(label="convert", key="length_convert"):
            converted_length = convert_length(
                length_input, cast(str, convert_from), cast(str, convert_to)
            )
            st.success(
                f"{length_input} {convert_from} = {converted_length} {convert_to}"
            )

with tab2:
    with st.form("weight", border=False):
        weight_input = st.number_input(
            "Enter the weight to be converted", value=0.0, min_value=0.0, required=True
        )
        convert_from = st.selectbox(
            "Unit to convert from",
            ("milligram", "gram", "kilogram"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="from_weight_unit",
        )
        convert_to = st.selectbox(
            "Unit to convert to",
            ("milligram", "gram", "kilogram"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="to_weight_unit",
        )

        if submit := st.form_submit_button(label="convert", key="weight_convert"):
            converted_weight = convert_weight(
                weight_input, cast(str, convert_from), cast(str, convert_to)
            )
            st.success(
                f"{weight_input} {convert_from} = {converted_weight} {convert_to}"
            )