import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="AI Healthcare Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 AI-Based Healthcare Assistance")
st.subheader("Health Monitoring and Risk Awareness")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Patient Registration",
     "Health Monitoring", "Healthcare Chatbot", "Dashboard"]
)

if menu == "Home":
    st.write("Welcome to AI Healthcare Assistant!")
    st.info("Monitor health information and access basic healthcare guidance.")

elif menu == "Patient Registration":

    st.header("Patient Registration")

    pid = st.text_input("Patient ID")
    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=1, max_value=120)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    if st.button("Register Patient"):

        patient = pd.DataFrame([{
            "Patient_ID": pid,
            "Name": name,
            "Age": age,
            "Gender": gender
        }])

        if pid and name:
            if os.path.exists("patients.csv"):
                patient.to_csv(
                    "patients.csv",
                    mode="a",
                    header=False,
                    index=False
                )
            else:
                patient.to_csv("patients.csv", index=False)

            st.success("Patient Registered Successfully!")

        else:
            st.warning("Enter Patient ID and Name")

elif menu == "Health Monitoring":

    st.header("Health Monitoring")

    pid = st.text_input("Patient ID")
    systolic = st.number_input("Systolic BP", min_value=0)
    diastolic = st.number_input("Diastolic BP", min_value=0)
    sugar = st.number_input("Blood Sugar (mg/dL)", min_value=0.0)
    heart = st.number_input("Heart Rate (BPM)", min_value=0)
    temp = st.number_input("Temperature (°C)", min_value=0.0)

    if st.button("Save Health Record"):

        if pid and all(x > 0 for x in
                       [systolic, diastolic, sugar, heart, temp]):

            data = pd.DataFrame([{
                "Patient_ID": pid,
                "Systolic_BP": systolic,
                "Diastolic_BP": diastolic,
                "Blood_Sugar": sugar,
                "Heart_Rate": heart,
                "Temperature": temp
            }])

            if os.path.exists("health_records.csv"):
                data.to_csv(
                    "health_records.csv",
                    mode="a",
                    header=False,
                    index=False
                )
            else:
                data.to_csv("health_records.csv", index=False)

            st.success("Health Record Saved!")

        else:
            st.warning("Enter valid details")

elif menu == "Healthcare Chatbot":

    st.header("Healthcare Assistant")

    question = st.text_input("Ask a healthcare question")

    if st.button("Ask"):

        q = question.lower()

        if "sleep" in q:
            st.write("Good sleep supports overall health.")
            
        elif "bp" in q:
            st.write("eat fruits and regular physical activities")

        elif "sugar" in q:
            st.write("avoid sweets")
            
        elif "stress" in q or "anxiety" in q:
            st.write("Practice relaxation techniques, take breaks, and consider talking to a professional if it persists.")
            
        elif "diet" in q or "nutrition" in q or "food" in q:
            st.write("Aim for balanced meals with whole grains, vegetables, lean protein, and healthy fats.")
            
        elif "vaccine" in q or "vaccination" in q:
            st.write("Keep immunizations up to date according to local health guidelines and your doctor's advice.")
            
        elif "headache" in q or "migraine" in q:
            st.write("Rest in a quiet room, stay hydrated, and seek care if it is severe, sudden, or accompanied by vision changes.")
            
        elif "cough" in q or "cold" in q:
            st.write("Get rest, stay hydrated, and consult a doctor if you have trouble breathing or high fever.")
            
        elif "medicine" in q or "medication" in q or "tablet" in q:
            st.write("Follow your prescription dosage carefully and never stop or double doses without medical guidance.")
            
        elif "checkup" in q or "screening" in q:
            st.write("Schedule routine preventive checkups and lab screenings as recommended by your doctor.")
            
        elif "water" in q:
            st.write("Drink minimum 3 litres of water at regular time intervals.")

        elif "exercise" in q:
            st.write("Physical activity supports good health.")

        elif "fever" in q:
            st.write("Monitor symptoms and seek medical advice.")

        else:
            st.write("Please consult a healthcare professional.")

elif menu == "Dashboard":

    st.header("Health Records Dashboard")

    if os.path.exists("health_records.csv"):

        df = pd.read_csv("health_records.csv")

        st.dataframe(df)

        st.metric("Total Records", len(df))

    else:
        st.info("No health records available yet.")

