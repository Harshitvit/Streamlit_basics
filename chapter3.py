import streamlit as st

st.title("Drinks taste poll")

col1 ,col2 = st.columns(2)

with col1:
    st.header("Tea")
    st.image("https://www.google.com/imgres?q=tea%20images&imgurl=https%3A%2F%2Fimages.onlymyhealth.com%2Fimported%2Fimages%2F2024%2FSeptember%2F06_Sep_2024%2Fmn.jpg&imgrefurl=https%3A%2F%2Fwww.onlymyhealth.com%2Fhow-to-manage-tea-addiction-1725605373&docid=vPAhFSlbTTf4iM&tbnid=hCbc7xJllbTeGM&vet=12ahUKEwinp5iV5viPAxVwSWwGHXu7CpcQM3oECCsQAA..i&w=1200&h=675&hcb=2&ved=2ahUKEwinp5iV5viPAxVwSWwGHXu7CpcQM3oECCsQAA")
    vote1 = st.button("Tea")

with col2:
    st.header("Coffee")
    st.image("https://www.thespruceeats.com/thmb/1JHjv2bX3k9g0v8XhWc1J3j5t8g=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/coffee-beans-in-a-burlap-bag-GettyImages-157552591-5c7b1f6c46e0fb0001f7d4a4.jpg")
    vote2 = st.button("Coffee")    

if vote1:
    st.success("You voted for Tea")
elif vote2:
    st.success("You voted for Coffee")  
else:
    st.warning("Please vote for your favourite drink")


name =st.sidebar.text_input("Enter your name")
drinks =st.sidebar.selectbox("Select your favourite drink",["Tea","Coffee","Juice","Water"])
st.sidebar.write(f"Hello {name}, you selected {drinks} as your favourite drink")



with st.expander(f"show how {drinks} are made"):
    st.write("Here is how {drinks} are made...")
    if drinks == "Tea":
        st.image("https://www.indianhealthyrecipes.com/wp-content/uploads/2020/04/how-to-make-tea.jpg") 
