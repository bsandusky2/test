import streamlit as st

st.set_page_config(page_title="Simple Streamlit App", page_icon="✨")

st.title("✨ Hello from Streamlit!")
st.write("This is a super simple Streamlit app to get you started.")

name = st.text_input("What’s your name?")
if name:
    st.success(f"Great to meet you, {name}! 🎉")

number = st.slider("Pick a number", 1, 100, 50)
st.write(f"You selected: **{number}**")

if st.button("Click me"):
    st.balloons()
    st.write("You clicked the button! 🎈")
