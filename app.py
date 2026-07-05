import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="EduGen AI", page_icon="🎓", layout="wide")

st.title("🎓 EduGen AI")
st.subheader("Intelligent Learning Assistant")

st.sidebar.title("Modules")
module = st.sidebar.selectbox(
    "Choose a Module",
    [
        "Home",
        "Student Performance Prediction",
        "PDF Summarization",
        "AI Chatbot",
        "Quiz Generator"
    ]
)

# ---------------- HOME ---------------- #

if module == "Home":

    st.header("Welcome to EduGen AI")

    st.write("""
EduGen AI is an intelligent learning assistant that combines:

✅ Machine Learning

✅ Deep Learning

✅ NLP

✅ Generative AI

Features:

• Student Performance Prediction

• PDF Summarization

• AI Chatbot

• Quiz Generation
""")

# ----------- STUDENT PREDICTION ------------ #

elif module == "Student Performance Prediction":

    st.header("📊 Student Performance Prediction")

    study_hours = st.slider("Study Hours per Day", 0, 12, 5)

    attendance = st.slider("Attendance (%)", 0, 100, 75)

    assignments = st.slider("Assignments Completed", 0, 10, 7)

    # Sample dataset

    data = pd.DataFrame({
        "StudyHours":[1,2,3,4,5,6,7,8,9,10],
        "Attendance":[50,55,60,65,70,75,80,85,90,95],
        "Assignments":[2,3,4,5,6,7,8,9,10,10],
        "Score":[35,40,48,56,63,72,80,86,92,98]
    })

    X = data[["StudyHours","Attendance","Assignments"]]

    y = data["Score"]

    model = LinearRegression()

    model.fit(X,y)

    prediction = model.predict([[study_hours,attendance,assignments]])

    if st.button("Predict Score"):

        st.success(f"Predicted Score : {prediction[0]:.2f}")

        if prediction>=75:

            st.balloons()

            st.success("Excellent Performance!")

        elif prediction>=50:

            st.info("Good Performance!")

        else:

            st.warning("Needs Improvement")

# -------- Remaining Modules -------- #

elif module == "PDF Summarization":

    st.header("📄 PDF Summarization")

    st.info("This module will summarize uploaded PDFs using the Gemini API.")

elif module == "AI Chatbot":

    st.header("🤖 AI Chatbot")

    st.info("Coming Soon...")

elif module == "Quiz Generator":

    st.header("📝 Quiz Generator")

    st.info("Coming Soon...")