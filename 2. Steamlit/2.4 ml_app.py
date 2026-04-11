"""
STREAMLIT + ML APP (BEGINNER GUIDE)

WHAT THIS APP DOES:
- Loads a dataset (Iris flower data)
- Trains a model (RandomForest)
- Takes user input (flower measurements)
- Predicts the flower type

KEY STREAMLIT CONCEPTS USED:

- st.sidebar.* → creates UI on the left side
- st.slider() → user inputs numeric values
- st.write() → display output
- @st.cache_data → saves function output (faster, avoids reloading data)

DATA FLOW:
User Input → Model → Prediction → Display

NOTE:
- ML model details can be learned later
- Focus here = how data flows through the app

---------------------------------------------------
"""

import streamlit as st
import pandas as pd

# Dataset + ML model imports
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier


# Cache the data loading function (runs once, improves performance)
@st.cache_data
def load_data():
    iris = load_iris()  # load dataset from sklearn

    # Convert to pandas DataFrame
    df = pd.DataFrame(iris.data, columns=iris.feature_names)

    # Add target column (flower type as numbers)
    df['species'] = iris.target

    return df, iris.target_names


# Load data
df, target_names = load_data()


# Create and train the ML model
model = RandomForestClassifier()

# df.iloc[:, :-1] → all columns except last (features)
# df['species'] → target column (what we want to predict)
model.fit(df.iloc[:, :-1], df['species'])


# ------------------ USER INPUT (SIDEBAR) ------------------

st.sidebar.title("Input Features")

# Sliders take min and max from dataset → realistic input range
sepal_length = st.sidebar.slider(
    "Sepal length",
    float(df['sepal length (cm)'].min()),
    float(df['sepal length (cm)'].max())
)

sepal_width = st.sidebar.slider(
    "Sepal width",
    float(df['sepal width (cm)'].min()),
    float(df['sepal width (cm)'].max())
)

petal_length = st.sidebar.slider(
    "Petal length",
    float(df['petal length (cm)'].min()),
    float(df['petal length (cm)'].max())
)

petal_width = st.sidebar.slider(
    "Petal width",
    float(df['petal width (cm)'].min()),
    float(df['petal width (cm)'].max())
)


# Combine all inputs into a single row (like training data format)
input_data = [[sepal_length, sepal_width, petal_length, petal_width]]


# ------------------ PREDICTION ------------------

# Model predicts numeric class (0,1,2)
prediction = model.predict(input_data)

# Convert numeric class → actual flower name
predicted_species = target_names[prediction[0]]


# ------------------ OUTPUT ------------------

st.write("Prediction")
st.write(f"The predicted species is: {predicted_species}")
