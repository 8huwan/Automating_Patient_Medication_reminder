#!/usr/bin/env python3
"""
Database Initialization Script

This script initializes the hospital.db SQLite database with all required tables.
Run this script once at the beginning or whenever you need to reset the database.

Usage:
    python scripts/init_db.py
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import init_database
from config.config import DATABASE_PATH

def main():
    """Main function to initialize the database."""
    try:
        # Create database directory if it doesn't exist
        db_dir = os.path.dirname(DATABASE_PATH)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
        
        # Initialize the database
        init_database()
        
        print("\n" + "="*50)
        print("Database Initialization Complete!")
        print("="*50)
        print(f"Database location: {os.path.abspath(DATABASE_PATH)}")
        print("\nDatabase Schema:")
        print("-" * 50)
        print("Tables created:")
        print("  • patients")
        print("  • prescriptions")
        print("  • medicines")
        print("  • sms_logs")
        print("-" * 50)
        print("\nNext steps:")
        print("  1. Configure your .env file with Twilio credentials")
        print("  2. Run 'python scripts/add_data.py' to add sample data")
        print("  3. Run 'python scripts/run_reminder.py' to start the reminder service")
        print("="*50)
        
        return 0
        
    except Exception as e:
        print(f"Error initializing database: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
