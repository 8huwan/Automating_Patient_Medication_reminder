#!/usr/bin/env python3
"""
Medication Reminder Engine

This script continuously monitors medication schedules and sends SMS reminders
to patients using Twilio.
"""

import sys
import time
from datetime import datetime, timedelta
from src.db import get_connection, close_connection
from config.config import (
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER,
    REMINDER_INTERVAL_SECONDS,
    REMINDER_OFFSET_MINUTES,
    validate_config
)

try:
    from twilio.rest import Client
except ImportError:
    print("Error: twilio package not installed. Run: pip install twilio")
    sys.exit(1)


def send_reminder_sms(patient_id, name, phone, medicine, dosage_time, client, twilio_number):
    """
    Send SMS reminder to a patient.
    """
    try:
        message_text = f"Reminder: Hello {name}, please take {medicine} at {dosage_time}"
        
        message = client.messages.create(
            body=message_text,
            from_=twilio_number,
            to=phone
        )
        
        # Log the SMS in database
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO sms_logs (patient_id, message, status, sent_time)
        VALUES (?, ?, 'sent', ?)
        """, (patient_id, message_text, datetime.now()))
        
        conn.commit()
        close_connection(conn)
        
        print(f"✓ SMS sent to {name} ({phone}): SID {message.sid}")
        return True
        
    except Exception as e:
        print(f"✗ Error sending SMS: {e}")
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO sms_logs (patient_id, message, status, sent_time)
            VALUES (?, ?, 'failed', ?)
            """, (patient_id, f"Failed to send reminder for {medicine}", datetime.now()))
            conn.commit()
            close_connection(conn)
        except:
            pass
        return False


def fetch_due_medicines():
    """
    Fetch all medicines that are due for reminders.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT 
            patients.patient_id,
            patients.name, 
            patients.phone, 
            medicines.medicine_name, 
            medicines.dosage_time
        FROM medicines
        JOIN prescriptions ON medicines.prescription_id = prescriptions.prescription_id
        JOIN patients ON prescriptions.patient_id = patients.patient_id
        """)
        
        records = cursor.fetchall()
        close_connection(conn)
        return records
        
    except Exception as e:
        print(f"✗ Error fetching medicines: {e}")
        return []


def run_reminder_engine():
    """Main reminder engine loop."""
    validate_config()
    
    if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
        print("✗ Error: Twilio credentials not configured.")
        print("  Please set TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN in .env file")
        return 1
    
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    except Exception as e:
        print(f"✗ Error initializing Twilio client: {e}")
        return 1
    
    print("="*60)
    print("Medication Reminder Engine Started")
    print("="*60)
    print(f"Checking for reminders every {REMINDER_INTERVAL_SECONDS} seconds")
    print(f"Reminders will be sent {REMINDER_OFFSET_MINUTES} minutes before scheduled time")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            now = datetime.now()
            medicines = fetch_due_medicines()
            
            for record in medicines:
                patient_id, name, phone, medicine, dosage_time = record
                
                try:
                    med_time = datetime.strptime(dosage_time, "%H:%M")
                    med_time = now.replace(
                        hour=med_time.hour,
                        minute=med_time.minute,
                        second=0,
                        microsecond=0
                    )
                    
                    reminder_time = med_time - timedelta(minutes=REMINDER_OFFSET_MINUTES)
                    
                    time_diff = abs((now - reminder_time).total_seconds())
                    if time_diff < REMINDER_INTERVAL_SECONDS:
                        send_reminder_sms(
                            patient_id, name, phone, medicine, dosage_time,
                            client, TWILIO_PHONE_NUMBER
                        )
                        
                except ValueError as e:
                    print(f"✗ Error parsing time for patient {name}: {e}")
                    
            time.sleep(REMINDER_INTERVAL_SECONDS)
            
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("Reminder Engine Stopped")
        print("="*60)
        return 0
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(run_reminder_engine())
