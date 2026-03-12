#!/usr/bin/env python3
"""
Test Twilio SMS

A simple script to test if Twilio SMS is working.
Update phone numbers before running.

Usage:
    python scripts/test_twilio.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.config import (
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER
)

try:
    from twilio.rest import Client
except ImportError:
    print("Error: twilio package not installed. Run: pip install twilio")
    sys.exit(1)

def test_sms():
    """Test sending an SMS via Twilio."""
    if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
        print("✗ Error: Twilio credentials not configured in .env file")
        print("Please configure TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN")
        return 1
    
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Replace with actual test phone number
        test_phone = input("Enter your phone number (with country code, e.g., +918178067057): ").strip()
        
        message_text = "Hello! This is a test SMS from Hospital Reminder System."
        
        print(f"\nSending SMS to {test_phone}...")
        print(f"Message: {message_text}\n")
        
        message = client.messages.create(
            body=message_text,
            from_=TWILIO_PHONE_NUMBER,
            to=test_phone
        )
        
        print(f"✓ Message sent successfully!")
        print(f"Message SID: {message.sid}")
        print(f"Status: {message.status}")
        return 0
        
    except Exception as e:
        print(f"✗ Error sending SMS: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(test_sms())
