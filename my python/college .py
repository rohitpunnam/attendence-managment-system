import streamlit as st
import pandas as pd
from datetime import date
import os

st.title("💪 Body Measurement Tracker")

# Input fields
st.header("Enter Today's Measurements")

today = date.today()

weight = st.number_input("Weight (kg)", min_value=0.0)
chest = st.number_input("Chest (cm)", min_value=0.0)
waist = st.number_input("Waist (cm)", min_value=0.0)
arms = st.number_input("Arms (cm)", min_value=0.0)
thighs = st.number_input("Thighs (cm)", min_value=0.0)

# Save button
if st.button("Save Data"):
    new_data = {
        "Date": today,
        "Weight": weight,
        "Chest": chest,
        "Waist": waist,
        "Arms": arms,
        "Thighs": thighs
    }

    file = "data.csv"

    if os.path.exists(file):
        df = pd.read_csv(file)
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    else:
        df = pd.DataFrame([new_data])

    df.to_csv(file, index=False)

    st.success("Data Saved Successfully!")

# Show data
st.header("📊 Progress History")

if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    st.dataframe(df)

    st.line_chart(df.set_index("Date")[["Weight", "Chest", "Waist"]])
else:
    st.info("No data yet. Start adding measurements!")