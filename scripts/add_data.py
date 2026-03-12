#!/usr/bin/env python3
"""
Sample Data Addition Script

This script adds sample patient and medication data to the database.
Make sure you've run scripts/init_db.py first to initialize the database.

Usage:
    python scripts/add_data.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import get_connection, close_connection

def add_sample_data():
    """Add sample patient and medication data."""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Insert patient
        cursor.execute("""
        INSERT INTO patients (name, phone, age, gender)
        VALUES ('Rahul Sharma', '+918178067057', 35, 'Male')
        """)

        patient_id = cursor.lastrowid
        print(f"✓ Patient added: {patient_id}")

        # Insert prescription
        cursor.execute("""
        INSERT INTO prescriptions (patient_id, precautions, diet)
        VALUES (?, 'Avoid oily food', 'Light diet for 3 days')
        """, (patient_id,))

        prescription_id = cursor.lastrowid
        print(f"✓ Prescription added: {prescription_id}")

        # Insert medicines
        cursor.execute("""
        INSERT INTO medicines (prescription_id, medicine_name, dosage, dosage_time, duration_days)
        VALUES (?, 'Paracetamol', 'Twice daily', '09:00', 5)
        """, (prescription_id,))
        print("✓ Medicine 1 added: Paracetamol")

        cursor.execute("""
        INSERT INTO medicines (prescription_id, medicine_name, dosage, dosage_time, duration_days)
        VALUES (?, 'Antibiotic', 'Once daily', '18:00', 5)
        """, (prescription_id,))
        print("✓ Medicine 2 added: Antibiotic")

        conn.commit()
        close_connection(conn)
        
        print("\n✓ Sample data added successfully!")
        return 0

    except Exception as e:
        print(f"✗ Error adding data: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(add_sample_data())
