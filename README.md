# 🏥 Health Prediction Application

## Project Overview

The Health Prediction Application is a Python-based web application developed using Streamlit and SQLite. It allows users to manage patient health records and generate basic health risk predictions based on blood test results.

The application demonstrates CRUD operations, data validation, database integration, and AI-inspired health prediction logic.

---

## Features

### Patient Management
- Create Patient Records
- View Patient Records
- Update Patient Records
- Delete Patient Records

### Health Prediction
The application predicts potential health risks based on:

- Glucose Level
- Haemoglobin Level
- Cholesterol Level

Possible Predictions:
- Healthy
- High Diabetes Risk
- High Heart Disease Risk
- Possible Anemia
- Multiple Risk Conditions

### Data Validation
- Email format validation
- Date of Birth validation
- Numeric validation for medical values

### Dashboard
- Total Patients Count
- Healthy Patients Count
- Download Records as CSV

### Database Storage
- SQLite Database
- Persistent Data Storage

---

## Technology Stack

### Frontend
- Streamlit

### Backend
- Python

### Database
- SQLite

### Libraries
- Streamlit
- Pandas
- SQLite3
- Regular Expressions (re)

---

## Project Structure

Health-Prediction-App

├── app.py

├── database.py

├── prediction.py

├── patients.db

├── requirements.txt

└── README.md

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/health-prediction-app.git
```

### Navigate to Project Folder

```bash
cd health-prediction-app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python -m streamlit run app.py
```

---

## How the Prediction Works

The application evaluates patient blood test results and generates health predictions based on predefined rules:

### Diabetes Risk
If Glucose > 140

### Heart Disease Risk
If Cholesterol > 240

### Anemia Risk
If Haemoglobin < 12

### Healthy
If none of the above conditions are detected

---

## Sample Workflow

1. Enter Patient Details
2. Submit Patient Record
3. Application Generates Prediction
4. Record Stored in Database
5. View, Update, or Delete Records
6. Export Data as CSV

---

## Future Enhancements

- Integration with Real AI/ML Models
- REST API Integration
- User Authentication
- Cloud Database Support
- Healthcare Analytics Dashboard
- Predictive Machine Learning Models

---

## Author

Prathisha Krishnamoorthy

Junior AI/ML Developer Assessment Submission