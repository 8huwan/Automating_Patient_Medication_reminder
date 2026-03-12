# Setup Guide

Complete step-by-step guide to set up the Hospital Medication Reminder System.

## Prerequisites

- Python 3.7+
- pip (Python package manager)
- Git (for version control)
- Twilio account (for SMS functionality)

## Installation Steps

### 1. Clone the Repository
```bash
cd Desktop
git clone <repository-url>
cd Automating_Patient_Medication_reminder
```

### 2. Create Virtual Environment (Optional but Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example configuration:
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` file and add your Twilio credentials:
```
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
DATABASE_PATH=data/hospital.db
REMINDER_INTERVAL_SECONDS=60
REMINDER_OFFSET_MINUTES=15
```

### 5. Get Twilio Credentials

1. Go to [twilio.com](https://www.twilio.com/)
2. Sign up or log in
3. Go to Console > Account > API Keys & Tokens
4. Copy your **Account SID** and **Auth Token**
5. Get a **Twilio Phone Number** from Phone Numbers section
6. Add these to your `.env` file

### 6. Initialize Database
```bash
python scripts/init_db.py
```

Output should show:
```
==================================================
Database Initialization Complete!
==================================================
Database location: C:\...\data\hospital.db

Database Schema:
Tables created:
  • patients
  • prescriptions
  • medicines
  • sms_logs
```

### 7. Add Sample Data (Optional)
```bash
python scripts/add_data.py
```

### 8. Test Twilio (Optional)
```bash
python scripts/test_twilio.py
```

### 9. Start the Reminder Engine
```bash
python scripts/run_reminder.py
```

You should see:
```
============================================================
Medication Reminder Engine Started
============================================================
Checking for reminders every 60 seconds
Reminders will be sent 15 minutes before scheduled time
Press Ctrl+C to stop
```

## Folder Structure

```
Automating_Patient_Medication_reminder/
│
├── src/                          # Application source code
│   ├── __init__.py
│   ├── db.py                     # Database operations
│   └── reminder_engine.py        # SMS reminder service
│
├── config/                       # Configuration files
│   ├── __init__.py
│   └── config.py                 # Load .env variables
│
├── scripts/                      # Utility scripts
│   ├── init_db.py               # Initialize database
│   ├── add_data.py              # Add sample data
│   ├── run_reminder.py          # Start reminder engine
│   └── test_twilio.py           # Test SMS functionality
│
├── data/                         # Data directory
│   ├── .gitkeep
│   └── hospital.db              # SQLite database (auto-generated)
│
├── docs/                         # Documentation
│   ├── DATABASE_SCHEMA.md
│   ├── SETUP_GUIDE.md
│   └── API_REFERENCE.md
│
├── tests/                        # Test files
│   └── __init__.py
│
├── .env                          # Environment variables (CREATE FROM .env.example)
├── .env.example                  # Example environment file
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── README.md                     # Main documentation
│
└── legacy/                       # Legacy files (not used)
    ├── hospital_db.py
    └── from twilio.py
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'twilio'"
```bash
pip install -r requirements.txt
```

### "database not found"
```bash
python scripts/init_db.py
```

### ".env not found"
```bash
copy .env.example .env
# Then edit .env with your credentials
```

### "Twilio credentials not configured"
1. Check that `.env` file exists
2. Verify TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN are set
3. Restart the application

### "SMS not sending"
- Verify phone numbers include country code (e.g., +918178067057)
- Check Twilio account has SMS credits
- Review SMS logs in database

## Next Steps

1. **Customize Patient Data:** Edit `scripts/add_data.py` to add real patient data
2. **Create Web Interface:** Build a Flask/Django app for management
3. **Add Database Backups:** Set up automated backup scripts
4. **Implement Logging:** Replace print statements with proper logging
5. **Add Unit Tests:** Create tests in `tests/` directory

## Additional Resources

- [Twilio Documentation](https://www.twilio.com/docs)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Python Documentation](https://docs.python.org/)
