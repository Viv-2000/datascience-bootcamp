"""
STREAMLIT COMMAND CHEAT SHEET 

INPUT FUNCTIONS:
- st.text_input(label) → text input box (returns string)
- st.slider(label, min, max, default) → slider input (returns number)
- st.selectbox(label, options) → dropdown (returns selected value)
- st.file_uploader(label, type="csv") → upload file (returns file object)

DISPLAY FUNCTIONS:
- st.title(text) → big heading
- st.write(x) → display text, variables, DataFrames (most flexible)
- st.dataframe(df) → interactive table view
- st.table(df) → static table

CONTROL FLOW:
- Inputs return values → use normal Python (if, loops, etc.)
- Example:
    if name:
        st.write("Hello")

DATA HANDLING:
- pandas used for tables (pd.DataFrame)
- pd.read_csv(file) → read uploaded CSV
- df.to_csv("file.csv") → save locally

COMMONLY USED (easy + useful):
- st.button("Click") → returns True when clicked
- st.checkbox("Check") → returns True/False
- st.radio(label, options) → radio buttons
- st.multiselect(label, options) → select multiple
- st.line_chart(df), st.bar_chart(df) → quick charts
- st.success(), st.error(), st.warning() → messages

IMPORTANT:
- Script runs top → bottom every time user interacts
- No need for HTML/CSS/JS

---------------------------------------------------
"""

import streamlit as st
import pandas as pd

# App title
st.title("Streamlit Text Input")

# Text input (returns string)
name = st.text_input("Enter your name:")

# Slider input (returns integer)
age = st.slider("Select your age:", 0, 100, 25)

# Display output
st.write(f"Your age is {age}.")

# Dropdown selection
options = ["Python", "Java", "C++", "JavaScript"]
choice = st.selectbox("Choose your favorite language:", options)

st.write(f"You selected {choice}.")

# Conditional display (normal Python logic)
if name:
    st.write(f"Hello, {name}")

# Create sample DataFrame
data = {
    "Name": ["John", "Jane", "Jake", "Jill"],
    "Age": [28, 24, 35, 40],
    "City": ["New York", "Los Angeles", "Chicago", "Houston"]
}

df = pd.DataFrame(data)

# Save DataFrame as CSV (local file)
df.to_csv("sampledata.csv")

# Display DataFrame
st.write(df)

# File uploader (accepts CSV files)
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

# If file is uploaded → read and display
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)