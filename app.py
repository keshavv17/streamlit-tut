import streamlit as st
import pandas as pd
import numpy as np

#title of application
st.title("hello streamlit")

## display a simple text
st.write("This is a simple text")

# create a dataframe
df = pd.DataFrame({
    'first_column': [1,2,3,4],
    'second_column': [10, 20, 30, 40]
})

## display the dataframe
st.write("Here is the dataframe")
st.write(df)

## creating a line char
chart_data = pd.DataFrame(
    np.random.randn(20, 3),columns=['a', 'b', 'c']
)

st.line_chart(chart_data)