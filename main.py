import streamlit as st
from typing import cast # informs the type checker about the type you expect

# This returns the value unchanged. To the type checker this signals that the return value has the designated type, but at runtime we intentionally don’t check anything (we want this to be as fast as possible).
# The "casting" only takes place in the type-checking system, not at runtime.

from converter import convert_length, convert_weight, convert_temp


st.set_page_config(
    page_title="Unit Converter",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.title("Unit Converter")

tab1, tab2, tab3 = st.tabs(["Length", "Weight", "Temperature"])

with tab1:
    with st.form("length", border=False):
        unit_input = st.number_input(
            "Enter the length to be converted", value=0.0, min_value=0.0, required=True, key="length_input"
        )
        convert_from = st.selectbox(
            "Unit to convert from",
            ("mm", "cm", "m", "km"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="from_length_unit",
        )
        convert_to = st.selectbox(
            "Unit to convert to",
            ("mm", "cm", "m", "km"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="to_length_unit",
        )

        if submit := st.form_submit_button(label="convert", key="length_convert"):
            converted_length = convert_length(
                unit_input, cast(str, convert_from), cast(str, convert_to)
            )
            st.success(
                f"{unit_input} {convert_from} = {converted_length} {convert_to}"
            )

with tab2:
    with st.form("weight", border=False):
        unit_input = st.number_input(
            "Enter the weight to be converted", value=0.0, min_value=0.0, required=True, key="weight_input"
        )
        convert_from = st.selectbox(
            "Unit to convert from",
            ("mg", "g", "kg"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="from_weight_unit",
        )
        convert_to = st.selectbox(
            "Unit to convert to",
            ("mg", "g", "kg"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="to_weight_unit",
        )

        if submit := st.form_submit_button(label="convert", key="weight_convert"):
            converted_weight = convert_weight(
                unit_input, cast(str, convert_from), cast(str, convert_to)
            )
            st.success(
                f"{unit_input} {convert_from} = {converted_weight} {convert_to}"
            )

with tab3:
    with st.form("temp", border=False):
        unit_input = st.number_input(
            "Enter the temperature to be converted", value=0.0, required=True, key="temp_input"
        )
        convert_from = st.selectbox(
            "Unit to convert from",
            ("°C", "°F", "K"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="from_temp_unit",
        )
        convert_to = st.selectbox(
            "Unit to convert to",
            ("°C", "°F", "K"),
            index=None,
            placeholder="Select unit",
            required=True,
            key="to_temp_unit",
        )

        if submit := st.form_submit_button(label="convert", key="temp_convert"):
            converted_temp = convert_temp(
                unit_input, cast(str, convert_from), cast(str, convert_to)
            )
            st.success(
                f"{unit_input} {convert_from} = {converted_temp} {convert_to}"
            )