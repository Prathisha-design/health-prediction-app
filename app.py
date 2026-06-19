import streamlit as st
import pandas as pd
import re

from datetime import date

from prediction import predict

from database import (
    insert_patient,
    get_patients,
    delete_patient,
    update_patient
)

st.set_page_config(
    page_title="Health Prediction System",
    layout="wide"
)

st.title("🏥 Health Prediction System")

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Add Patient",
        "View Patients",
        "Update Patient",
        "Delete Patient"
    ]
)


def validate_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email)


# ==========================================
# ADD PATIENT
# ==========================================

if menu == "Add Patient":

    st.header("Add Patient")

    name = st.text_input(
        "Full Name"
    )

    dob = st.date_input(
        "Date of Birth"
    )

    email = st.text_input(
        "Email Address"
    )

    glucose = st.number_input(
        "Glucose",
        min_value=0.0
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0
    )

    if st.button("Save Patient"):

        valid = True

        if not validate_email(email):

            st.error(
                "Invalid Email Address"
            )

            valid = False

        if dob > date.today():

            st.error(
                "DOB cannot be future date"
            )

            valid = False

        if valid:

            remarks = predict(
                glucose,
                haemoglobin,
                cholesterol
            )

            insert_patient(
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )

            st.success(
                "Patient Saved Successfully"
            )


# ==========================================
# VIEW PATIENTS
# ==========================================

elif menu == "View Patients":

    st.header("Patient Records")

    records = get_patients()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Name",
                "DOB",
                "Email",
                "Glucose",
                "Haemoglobin",
                "Cholesterol",
                "Remarks"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader("Dashboard")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Patients",
                len(df)
            )

        with col2:

            healthy_count = len(
                df[
                    df["Remarks"]
                    .str.contains(
                        "Healthy",
                        na=False
                    )
                ]
            )

            st.metric(
                "Healthy Patients",
                healthy_count
            )

        csv = df.to_csv(
            index=False
        )

        st.download_button(
            "Download CSV",
            csv,
            "patients.csv",
            "text/csv"
        )

    else:

        st.info(
            "No patient records found"
        )


# ==========================================
# UPDATE PATIENT
# ==========================================

elif menu == "Update Patient":

    st.header("Update Patient")

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    name = st.text_input(
        "New Name"
    )

    dob = st.date_input(
        "New DOB"
    )

    email = st.text_input(
        "New Email"
    )

    glucose = st.number_input(
        "New Glucose",
        min_value=0.0,
        key="ug"
    )

    haemoglobin = st.number_input(
        "New Haemoglobin",
        min_value=0.0,
        key="uh"
    )

    cholesterol = st.number_input(
        "New Cholesterol",
        min_value=0.0,
        key="uc"
    )

    if st.button(
            "Update Patient"
    ):

        remarks = predict(
            glucose,
            haemoglobin,
            cholesterol
        )

        update_patient(
            patient_id,
            name,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success(
            "Patient Updated Successfully"
        )


# ==========================================
# DELETE PATIENT
# ==========================================

elif menu == "Delete Patient":

    st.header(
        "Delete Patient"
    )

    patient_id = st.number_input(
        "Patient ID to Delete",
        min_value=1,
        step=1
    )

    if st.button(
            "Delete Patient"
    ):

        delete_patient(
            patient_id
        )

        st.success(
            "Patient Deleted Successfully"
        )