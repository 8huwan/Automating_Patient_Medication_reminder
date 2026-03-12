# API Reference

## Database Module (`src/db.py`)

### `get_connection()`
Get a new database connection with foreign keys enabled.

**Returns:**
- `sqlite3.Connection`: Database connection object

**Example:**
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

# Use cursor...

close_connection(conn)
```

---

### `init_database()`
Initialize the database with all required tables if they don't exist.

**Creates:**
- `patients` table
- `prescriptions` table
- `medicines` table
- `sms_logs` table

**Example:**
```python
from src.db import init_database

init_database()
print("Database initialized!")
```

---

### `close_connection(conn)`
Close a database connection safely.

**Parameters:**
- `conn` (sqlite3.Connection): Database connection to close

**Example:**
```python
from src.db import get_connection, close_connection

conn = get_connection()
# ... use connection ...
close_connection(conn)
```

---

## Configuration Module (`config/config.py`)

### Variables

```python
from config.config import (
    DATABASE_PATH,           # str: Path to hospital.db
    TWILIO_ACCOUNT_SID,      # str: Twilio Account SID
    TWILIO_AUTH_TOKEN,       # str: Twilio Auth Token
    TWILIO_PHONE_NUMBER,     # str: Twilio phone number (+format)
    REMINDER_INTERVAL_SECONDS,  # int: Check interval (default: 60)
    REMINDER_OFFSET_MINUTES     # int: Minutes before medicine time (default: 15)
)
```

### `validate_config()`
Validate that required Twilio credentials are configured.

**Example:**
```python
from config.config import validate_config

validate_config()  # Prints warning if credentials missing
```

---

## Reminder Engine (`src/reminder_engine.py`)

### `run_reminder_engine()`
Start the medication reminder service.

**Returns:**
- `0`: Success
- `1`: Error

**Sets up:**
- Validates Twilio configuration
- Initializes Twilio client
- Starts infinite loop checking for due medicines
- Sends SMS reminders 15 minutes before scheduled time

**Example:**
```bash
python scripts/run_reminder.py
```

---

### `send_reminder_sms(...)`
Send SMS reminder to a patient.

**Parameters:**
- `patient_id` (int): Patient ID
- `name` (str): Patient name
- `phone` (str): Patient phone number
- `medicine` (str): Medicine name
- `dosage_time` (str): Time in HH:MM format
- `client`: Twilio client instance
- `twilio_number` (str): Twilio phone number

**Returns:**
- `True`: SMS sent successfully
- `False`: Error sending SMS

**Example:**
```python
from twilio.rest import Client
from src.reminder_engine import send_reminder_sms

client = Client(account_sid, auth_token)
send_reminder_sms(1, "John", "+1234567890", "Aspirin", "09:00", client, "+18149711873")
```

---

### `fetch_due_medicines()`
Fetch all medicines from database.

**Returns:**
- `list`: List of tuples (patient_id, name, phone, medicine_name, dosage_time)

**Example:**
```python
from src.reminder_engine import fetch_due_medicines

medicines = fetch_due_medicines()
for patient_id, name, phone, medicine, time in medicines:
    print(f"{name}: {medicine} at {time}")
```

---

## Database Query Examples

### Add a Patient
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO patients (name, phone, age, gender)
    VALUES (?, ?, ?, ?)
""", ("John Doe", "+1234567890", 45, "Male"))

patient_id = cursor.lastrowid
conn.commit()
close_connection(conn)

print(f"Patient added with ID: {patient_id}")
```

---

### Add a Prescription
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO prescriptions (patient_id, precautions, diet)
    VALUES (?, ?, ?)
""", (1, "No dairy", "Light meals"))

prescription_id = cursor.lastrowid
conn.commit()
close_connection(conn)
```

---

### Add a Medicine
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO medicines (prescription_id, medicine_name, dosage, dosage_time, duration_days)
    VALUES (?, ?, ?, ?, ?)
""", (1, "Aspirin", "Once daily", "09:00", 30))

conn.commit()
close_connection(conn)
```

---

### Get All Medicines for a Patient
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT m.medicine_name, m.dosage, m.dosage_time, m.duration_days
    FROM medicines m
    JOIN prescriptions pr ON m.prescription_id = pr.prescription_id
    WHERE pr.patient_id = ?
""", (1,))

medicines = cursor.fetchall()
close_connection(conn)

for med_name, dosage, time, days in medicines:
    print(f"{med_name}: {dosage} at {time} for {days} days")
```

---

### Get SMS Logs for a Patient
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT message, status, sent_time
    FROM sms_logs
    WHERE patient_id = ?
    ORDER BY sent_time DESC
    LIMIT 10
""", (1,))

logs = cursor.fetchall()
close_connection(conn)

for msg, status, time in logs:
    print(f"[{status}] {time}: {msg}")
```

---

### Get All Patients with Medications
```python
from src.db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT DISTINCT p.patient_id, p.name, p.phone
    FROM patients p
    JOIN prescriptions pr ON p.patient_id = pr.patient_id
    JOIN medicines m ON pr.prescription_id = m.prescription_id
""")

patients = cursor.fetchall()
close_connection(conn)

for pid, name, phone in patients:
    print(f"ID: {pid}, Name: {name}, Phone: {phone}")
```

---

## Environment Variables (.env)

```
# Database Configuration
DATABASE_PATH=data/hospital.db

# Twilio Configuration
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# Application Settings
REMINDER_INTERVAL_SECONDS=60
REMINDER_OFFSET_MINUTES=15
```

---

## Scripts

### `scripts/init_db.py`
Initialize database with schema.

```bash
python scripts/init_db.py
```

---

### `scripts/add_data.py`
Add sample patient and medication data.

```bash
python scripts/add_data.py
```

---

### `scripts/run_reminder.py`
Start the medication reminder service.

```bash
python scripts/run_reminder.py
```

Press `Ctrl+C` to stop.

---

### `scripts/test_twilio.py`
Test SMS sending via Twilio.

```bash
python scripts/test_twilio.py
```

---

## Error Handling

### Common Exceptions

```python
from src.db import get_connection

try:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    results = cursor.fetchall()
except sqlite3.OperationalError as e:
    print(f"Database error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
finally:
    close_connection(conn)
```

---

## Best Practices

1. **Always close connections:** Use `close_connection()` after operations
2. **Use parameterized queries:** Use `?` placeholders to prevent SQL injection
3. **Check credentials:** Call `validate_config()` before using Twilio
4. **Log errors:** Implement proper logging instead of print statements
5. **Handle exceptions:** Wrap database operations in try-except blocks
6. **Validate input:** Check phone numbers and times before saving to database

---

## Changelog

### Version 1.0.0
- Initial release
- Database schema with 4 tables
- SMS reminder service
- Twilio integration
