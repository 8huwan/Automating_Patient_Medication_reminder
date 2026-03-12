# Database Schema

## Overview
SQLite database for managing patient medication reminders.

## Tables

### patients
Stores patient information.

```sql
CREATE TABLE patients (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Fields:**
- `patient_id`: Unique identifier for each patient
- `name`: Patient's full name
- `phone`: Patient's phone number (with country code)
- `age`: Patient's age
- `gender`: Patient's gender
- `created_at`: Record creation timestamp

---

### prescriptions
Stores prescription details for patients.

```sql
CREATE TABLE prescriptions (
    prescription_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    precautions TEXT,
    diet TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
);
```

**Fields:**
- `prescription_id`: Unique identifier for each prescription
- `patient_id`: Foreign key to patients table
- `precautions`: Medical precautions for the patient
- `diet`: Diet restrictions for the patient
- `created_at`: Record creation timestamp

---

### medicines
Stores medicine details for prescriptions.

```sql
CREATE TABLE medicines (
    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prescription_id INTEGER NOT NULL,
    medicine_name TEXT NOT NULL,
    dosage TEXT,
    dosage_time TEXT,
    duration_days INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (prescription_id) REFERENCES prescriptions (prescription_id) ON DELETE CASCADE
);
```

**Fields:**
- `medicine_id`: Unique identifier for each medicine
- `prescription_id`: Foreign key to prescriptions table
- `medicine_name`: Name of the medicine
- `dosage`: Dosage instructions (e.g., "Twice daily")
- `dosage_time`: Time to take medicine (HH:MM format, 24-hour)
- `duration_days`: Number of days to take the medicine
- `created_at`: Record creation timestamp

---

### sms_logs
Stores SMS reminder logs.

```sql
CREATE TABLE sms_logs (
    sms_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    message TEXT,
    status TEXT,
    sent_time TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
);
```

**Fields:**
- `sms_id`: Unique identifier for each SMS log
- `patient_id`: Foreign key to patients table
- `message`: The SMS message content
- `status`: SMS status ("sent", "failed", etc.)
- `sent_time`: When the SMS was sent
- `created_at`: Record creation timestamp

---

## Relationships

```
patients (1) ----< (many) prescriptions
   |
   └──> (many) sms_logs

prescriptions (1) ----< (many) medicines
```

## Example Queries

### Get all medicines for a patient
```sql
SELECT p.name, m.medicine_name, m.dosage_time, m.duration_days
FROM medicines m
JOIN prescriptions pr ON m.prescription_id = pr.prescription_id
JOIN patients p ON pr.patient_id = p.patient_id
WHERE p.patient_id = 1;
```

### Get SMS logs for a patient
```sql
SELECT message, status, sent_time
FROM sms_logs
WHERE patient_id = 1
ORDER BY sent_time DESC;
```

### Get medicines due today
```sql
SELECT p.name, m.medicine_name, m.dosage_time
FROM medicines m
JOIN prescriptions pr ON m.prescription_id = pr.prescription_id
JOIN patients p ON pr.patient_id = p.patient_id;
```
