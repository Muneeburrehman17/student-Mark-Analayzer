import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(page_title="Student Marks Analyzer", layout="centered")
st.title("📘 Student Marks Analyzer")

# Input section
st.subheader("Enter Student Details")

name = st.text_input("Student Name")
math = st.number_input("Math Marks", 0, 100, step=1)
science = st.number_input("Science Marks", 0, 100, step=1)
english = st.number_input("English Marks", 0, 100, step=1)

if st.button("Analyze"):
    total = math + science + english
    percentage = round((total / 300) * 100, 2)

    # Grade calculation
    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    # Output results
    st.success(f"{name}'s Result")
    st.write(f"**Total Marks:** {total}/300")
    st.write(f"**Percentage:** {percentage}%")
    st.write(f"**Grade:** {grade}")

    # Visualization
    st.subheader("📊 Marks Chart")
    df = pd.DataFrame({
        "Subjects": ["Math", "Science", "English"],
        "Marks": [math, science, english]
    })

    fig, ax = plt.subplots()
    ax.bar(df["Subjects"], df["Marks"], color="skyblue")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Marks")
    ax.set_title(f"{name}'s Subject-wise Marks")
    st.pyplot(fig)
