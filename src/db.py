import sqlite3
import os
from config.config import DATABASE_PATH

def get_connection():
    """
    Get a database connection.
    
    Returns:
        sqlite3.Connection: Database connection object
    """
    conn = sqlite3.connect(DATABASE_PATH)
    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = ON")
    # Return rows as tuples instead of Row objects
    return conn

def init_database():
    """
    Initialize the database with required tables if they don't exist.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Patients table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Prescriptions table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS prescriptions (
        prescription_id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        precautions TEXT,
        diet TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
    )
    """)
    
    # Medicines table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicines (
        medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
        prescription_id INTEGER NOT NULL,
        medicine_name TEXT NOT NULL,
        dosage TEXT,
        dosage_time TEXT,
        duration_days INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (prescription_id) REFERENCES prescriptions (prescription_id) ON DELETE CASCADE
    )
    """)
    
    # SMS Logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sms_logs (
        sms_id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        message TEXT,
        status TEXT,
        sent_time TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
    )
    """)
    
    conn.commit()
    conn.close()
    
    print(f"Database initialized successfully at {DATABASE_PATH}")

def close_connection(conn):
    """
    Close a database connection safely.
    
    Args:
        conn (sqlite3.Connection): Database connection object
    """
    if conn:
        conn.close()
