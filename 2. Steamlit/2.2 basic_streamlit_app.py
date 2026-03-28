"""
STREAMLIT QUICK GUIDE (COMPACT)

What is Streamlit?
- A Python framework to build web apps (UI + charts + dashboards) using simple Python code.
- You write normal Python + st.* commands → it renders in browser.

How to run:
1. Install:
   pip install streamlit

2. Go to your file directory:
   cd path/to/project

3. Run:
   streamlit run app.py

IMPORTANT:
- Do NOT use: python app.py
- App runs at: http://localhost:8501

Core Concepts:
- st.title() → big heading
- st.write() → display text, tables, etc.
- st.dataframe() → display tables
- st.line_chart() → quick chart
- Script runs top → bottom every time user interacts

Common Use:
- Dashboards
- ML demos
- Data visualization
- Quick UI for backend projects

---------------------------------------
"""

import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Hello Streamlit")

# Simple text display
st.write("This is simple text.")

# Create a DataFrame (table)
df = pd.DataFrame({
    "first column": [1, 2, 3, 4],
    "second column": [10, 20, 30, 40]
})

# Display the DataFrame
st.write("Here is the DataFrame:")
st.write(df)

# Create random data (20 rows, 3 columns)
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

# Display as a line chart
st.line_chart(chart_data)