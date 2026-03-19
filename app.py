import streamlit as st
import pandas as pd

# Add a title
st.title('My First Streamlit App')
# Add some text
st.write('Hello, World!')
# Add a DataFrame
df = pd.DataFrame({'col1': [1,2,3]})
st.dataframe(df)