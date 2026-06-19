import sqlite3

conn = sqlite3.connect(
    "patients.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    dob TEXT,
    email TEXT,
    glucose REAL,
    haemoglobin REAL,
    cholesterol REAL,
    remarks TEXT
)
""")

conn.commit()


def insert_patient(
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks):

    cursor.execute("""
    INSERT INTO patients
    (
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    )
    VALUES(?,?,?,?,?,?,?)
    """,
                   (
                       name,
                       dob,
                       email,
                       glucose,
                       haemoglobin,
                       cholesterol,
                       remarks
                   ))

    conn.commit()


def get_patients():

    cursor.execute("""
    SELECT * FROM patients
    """)

    return cursor.fetchall()


def delete_patient(patient_id):

    cursor.execute("""
    DELETE FROM patients
    WHERE id = ?
    """,
                   (patient_id,))

    conn.commit()


def update_patient(
        patient_id,
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks):

    cursor.execute("""
    UPDATE patients
    SET
        name=?,
        dob=?,
        email=?,
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?
    WHERE id=?
    """,
                   (
                       name,
                       dob,
                       email,
                       glucose,
                       haemoglobin,
                       cholesterol,
                       remarks,
                       patient_id
                   ))

    conn.commit()