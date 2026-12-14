import streamlit as st

st.set_page_config(
    page_title="Unit Converter",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.title("Unit Converter")

tab1, tab2, tab3 = st.tabs(["Length", "Weight", "Temperature"])

with tab1:
    length_input = st.text_input(
        "Enter the length to be converted", value=0.0, required=True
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


# with tab2:
#     weight_input = st.text_input("Enter the weight to be converted", value=0.0)
#     convert_from = st.selectbox(
#         "Unit to convert from", ("millimeter", "centimeter", "meter", "kilometer"),
#         index=None,
#         placeholder="Select unit",
#         key="from_weight_unit"
#     )

#     convert_to = st.selectbox(
#             "Unit to convert to", ("millimeter", "centimeter", "meter", "kilometer"),
#             index=None,
#             placeholder="Select unit",
#              key="to_weight_unit"
#     )

# with tab3:
#     temp_input = st.text_input("Enter the temperature to be converted", value=0.0)
#     convert_from = st.selectbox(
#         "Unit to convert from", ("Celsius", "Fahrenheit", "Kelvin"),
#         index=None,
#         placeholder="Select unit",
#         key="from_temp_unit"
#     )

#     convert_to = st.selectbox(
#         "Unit to convert to", ("Celsius", "Fahrenheit", "Kelvin"),
#         index=None,
#         placeholder="Select unit",
#         key="to_temp_unit"
#     )
