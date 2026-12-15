import streamlit as st
from typing import cast  # informs the type checker about the type you expect

# This returns the value unchanged. To the type checker this signals that the return value has the designated type, but at runtime we intentionally don’t check anything (we want this to be as fast as possible).
# The "casting" only takes place in the type-checking system, not at runtime.

from converter import convert_length, convert_weight, convert_temp

st.set_page_config(
    page_title="Unit Converter",
    layout="centered",
    page_icon="🔁",
    initial_sidebar_state="collapsed",
)


st.title("Unit Converter")

if "length_result" not in st.session_state:
    st.session_state.length_result = None
if "weight_result" not in st.session_state:
    st.session_state.weight_result = None
if "temp_result" not in st.session_state:
    st.session_state.temp_result = None


def reset(quantity):
    st.session_state[f"{quantity}_input"] = 0.0
    st.session_state[f"from_{quantity}_unit"] = None
    st.session_state[f"to_{quantity}_unit"] = None
    st.session_state[f"{quantity}_result"] = None


tab1, tab2, tab3 = st.tabs(["Length", "Weight", "Temperature"])

with tab1:
    with st.form("length", border=False):
        unit_input = st.number_input(
            "Enter the length to be converted",
            value="min",
            min_value=0.0,
            required=True,
            key="length_input",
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

        length_submit = st.form_submit_button(label="Convert", key="length_convert")

# Inside the form, define input widgets and the submit button; outside the form, process submitted data, perform calculations, display results, and handle other actions.
    if length_submit:        
        converted_length = convert_length(
            unit_input, cast(str, convert_from), cast(str, convert_to)
        )

        st.session_state.length_result = f"{unit_input} {convert_from} = {converted_length} {convert_to}"

    if st.session_state.get("length_result"):
        st.success(st.session_state.length_result)
        st.button("Reset", on_click=reset, args=("length",), key="length_reset")

with tab2:
    with st.form("weight", border=False):
        unit_input = st.number_input(
            "Enter the weight to be converted",
            value="min",
            min_value=0.0,
            required=True,
            key="weight_input",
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

        weight_submit = st.form_submit_button(label="Convert", key="weight_convert")

    if weight_submit:
        converted_weight = convert_weight(
            unit_input, cast(str, convert_from), cast(str, convert_to)
        )

        st.session_state.weight_result = f"{unit_input} {convert_from} = {converted_weight} {convert_to}"

    if st.session_state.get("weight_result"):
        st.success(st.session_state.weight_result)
        st.button("Reset", on_click=reset, args=("weight",), key="weight_reset")
            

with tab3:
    with st.form("temp", border=False):
        unit_input = st.number_input(
            "Enter the temperature to be converted",
            value=0.0,
            required=True,
            key="temp_input",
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

        temp_submit = st.form_submit_button(label="Convert", key="temp_convert")
        
    if temp_submit:
        converted_weight = convert_temp(
            unit_input, cast(str, convert_from), cast(str, convert_to)
        )

        st.session_state.temp_result = f"{unit_input} {convert_from} = {converted_weight} {convert_to}"
    if st.session_state.get("temp_result"):
        st.success(st.session_state.temp_result)
        st.button("Reset", on_click=reset, args=("temp",), key="temp_reset")