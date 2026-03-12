# Automating Patient Medication Reminder

A Python application that automatically sends SMS reminders to patients for their scheduled medications using Twilio.

## Features

- ✓ SQLite database with normalized schema
- ✓ Patient and medication management
- ✓ Automatic SMS reminders via Twilio
- ✓ SMS logging and tracking
- ✓ Environment-based configuration
- ✓ Database initialization script
- ✓ Best practices compliance (no credentials in code, .gitignore setup)

## Project Structure

```
Automating_Patient_Medication_reminder/
├── init_db.py                 # Database initialization script (RUN THIS FIRST!)
├── db.py                      # Database connection and helper functions
├── config.py                  # Configuration management from .env
├── hospital_db.py             # Legacy database script (use init_db.py instead)
├── add_data.py                # Sample data insertion script
├── reminder_engine.py         # Main reminder service
├── from twilio.py             # Simple SMS test script
├── requirements.txt           # Python dependencies
├── .env.example               # Example environment configuration
├── .gitignore                 # Git ignore rules
└── hospital.db               # SQLite database (auto-generated, not in git)
```

## Database Schema

### patients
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

### prescriptions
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

### medicines
```sql
CREATE TABLE medicines (
    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prescription_id INTEGER NOT NULL,
    medicine_name TEXT NOT NULL,
    dosage TEXT,
    dosage_time TEXT,                    -- Format: HH:MM (24-hour)
    duration_days INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (prescription_id) REFERENCES prescriptions (prescription_id) ON DELETE CASCADE
);
```

### sms_logs
```sql
CREATE TABLE sms_logs (
    sms_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    message TEXT,
    status TEXT,                         -- 'sent', 'failed', etc.
    sent_time TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
);
```

## Setup Instructions

### 1. Clone or Download the Project
```bash
cd Automating_Patient_Medication_reminder
```

### 2. Create a Virtual Environment (Optional but Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
# Copy the example configuration
cp .env.example .env

# Edit .env and add your Twilio credentials
# Windows: notepad .env
# macOS/Linux: nano .env
```

Replace the following in `.env`:
```
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
```

**Get Twilio Credentials:**
1. Sign up at [twilio.com](https://www.twilio.com/)
2. Go to Console > Account > API Keys & Tokens
3. Copy your Account SID and Auth Token
4. Get a Twilio phone number from the Phone Numbers section

### 5. Initialize the Database
```bash
python init_db.py
```

This will:
- Create the `hospital.db` SQLite database
- Initialize all required tables with proper schema
- Display confirmation message

### 6. Add Sample Data (Optional)
```bash
python add_data.py
```

This adds a sample patient "Rahul Sharma" with medications.

### 7. Start the Reminder Engine
```bash
python reminder_engine.py
```

The reminders will now start running! The engine:
- Checks for due reminders every 60 seconds
- Sends SMS 15 minutes before scheduled medication time
- Logs all SMS activity in the `sms_logs` table
- Press `Ctrl+C` to stop

## Usage Examples

### Add a New Patient and Medication Programmatically

```python
from db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

# Add patient
cursor.execute("""
    INSERT INTO patients (name, phone, age, gender)
    VALUES ('John Doe', '+1234567890', 45, 'Male')
""")
patient_id = cursor.lastrowid

# Add prescription
cursor.execute("""
    INSERT INTO prescriptions (patient_id, precautions, diet)
    VALUES (?, 'No dairy', 'Balanced diet')
""", (patient_id,))
prescription_id = cursor.lastrowid

# Add medicine
cursor.execute("""
    INSERT INTO medicines (prescription_id, medicine_name, dosage, dosage_time, duration_days)
    VALUES (?, 'Aspirin', 'Once daily', '08:00', 30)
""", (prescription_id,))

conn.commit()
close_connection(conn)
```

### Query Medicine Schedules

```python
from db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT p.name, m.medicine_name, m.dosage_time, m.duration_days
    FROM medicines m
    JOIN prescriptions pr ON m.prescription_id = pr.prescription_id
    JOIN patients p ON pr.patient_id = p.patient_id
    ORDER BY m.dosage_time
""")

for row in cursor.fetchall():
    print(f"{row[0]}: {row[1]} at {row[2]} for {row[3]} days")

close_connection(conn)
```

### View SMS Logs

```python
from db import get_connection, close_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT p.name, s.message, s.status, s.sent_time
    FROM sms_logs s
    JOIN patients p ON s.patient_id = p.patient_id
    ORDER BY s.sent_time DESC
    LIMIT 10
""")

for row in cursor.fetchall():
    print(f"{row[0]}: {row[1]} - Status: {row[2]} at {row[3]}")

close_connection(conn)
```

## Configuration Options

Edit `.env` to customize:

```env
# Database location
DATABASE_PATH=hospital.db

# Reminder timing
REMINDER_INTERVAL_SECONDS=60          # Check interval
REMINDER_OFFSET_MINUTES=15            # Minutes before medicine time

# Twilio credentials (REQUIRED for SMS)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
```

## API Reference

### db.py

#### `get_connection()`
Get a new database connection.
```python
conn = get_connection()
cursor = conn.cursor()
# ... use cursor ...
close_connection(conn)
```

#### `init_database()`
Initialize database with all tables.
```python
from db import init_database
init_database()
```

#### `close_connection(conn)`
Close a database connection safely.
```python
close_connection(conn)
```

### config.py

```python
from config import (
    DATABASE_PATH,
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER,
    REMINDER_INTERVAL_SECONDS,
    REMINDER_OFFSET_MINUTES
)
```

## Troubleshooting

### "hospital.db not found"
**Solution:** Run `python init_db.py` first to initialize the database.

### "twilio package not installed"
**Solution:** Run `pip install -r requirements.txt`

### "Twilio credentials not configured"
**Solution:** 
1. Copy `.env.example` to `.env`
2. Add your actual Twilio credentials to `.env`
3. Restart the application

### "SMS not sending"
1. Verify Twilio credentials in `.env`
2. Check that phone numbers include country code (e.g., +1234567890)
3. Check SMS logs: patient phone might not be in valid format
4. Verify Twilio account has SMS credits

### Database locked error
**Solution:** Only one process can write to SQLite at a time. Ensure only one instance of `reminder_engine.py` is running.

## .gitignore Explained

The `.gitignore` file prevents sensitive/unnecessary files from being committed:

- `*.db` - Database files (regenerated via init_db.py)
- `.env` - Environment variables (contains Twilio credentials)
- `__pycache__/` - Python cache files
- `venv/` - Virtual environment (easily regenerated)

## Security Considerations

✓ **Credentials in .env:** Twilio credentials are loaded from `.env`, not hardcoded  
✓ **.env in .gitignore:** Prevents accidental credential leaks  
✓ **Database not in repo:** `*.db` is ignored, database is generated on first run  
✓ **Foreign Keys:** Database enforces referential integrity  
✓ **Input validation:** Consider adding validation for phone numbers and times in production

## Production Recommendations

1. **Database Backups:** Regularly backup `hospital.db`
2. **Error Logging:** Implement proper logging instead of print statements
3. **Rate Limiting:** Add delays between SMS sends to avoid Twilio rate limits
4. **Database Pool:** Use connection pooling for high traffic
5. **Authentication:** Add user authentication for the web interface
6. **Monitoring:** Monitor reminder engine uptime and SMS delivery rates
7. **Testing:** Add unit tests for database operations

## License

This project is open source. Modify as needed for your hospital management system.

## Support

For issues with:
- **Twilio:** See [Twilio documentation](https://www.twilio.com/docs)
- **SQLite:** See [SQLite documentation](https://www.sqlite.org/docs.html)
- **Python:** See [Python documentation](https://docs.python.org/)

---

**Last Updated:** March 2026
