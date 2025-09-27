import streamlit as st

st.title("Streamlit Practice App")

if st.button("Click Me"):
    st.write("Button clicked!")

st.number_input("Enter a number", min_value=0, max_value=100)
st.slider("Select a range", 0, 100, (25, 75))
st.text_area("Enter some text")
st.date_input("Select a date")
st.time_input("Select a time")