import streamlit as st

st.title("Streamlit Practice App")
st.subheader("A simple app to demonstrate Streamlit features")
st.text("This app includes text input, buttons, and displaying data.")
st.write("You can write text, data, and even Markdown!")

st.selectbox("Choose a number", [1, 2, 3, 4, 5])    
st.button("Click Me!")
st.checkbox("Check Me!")
st.radio("Pick one", ["Option 1", "Option 2", "Option3"])

