import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("GenAI Streamlit App")
st.write("Hello Aarya")
st.text("Let's start")
name = st.text_input("Enter name: ")
if st.button("Greet"):
    st.success(f"Hello, {name}")

# creating charts using pandas and numpy
df = pd.DataFrame(np.random.randn(10,2),columns=['A','B'])

st.line_chart(df)
st.bar_chart(df)

# sidebar, image & video
st.sidebar.title("Navigation")
st.image("https://images.unsplash.com/photo-1464822759023-fed622ff2c3b",
         caption="Beautiful Mountains")

st.video("https://www.youtube.com/watch?v=yKTEC1Y5bEQ&pp=ygUSc3RyZWFtbGl0IHR1dG9yaWFs")

# upload csv file
upload_csv = st.file_uploader("Upload a CSV file", type="csv")

if upload_csv:
    df = pd.read_csv(upload_csv)
    st.dataframe(df)