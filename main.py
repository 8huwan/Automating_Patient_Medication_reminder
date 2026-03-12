#!/usr/bin/env python3
"""
Main entry point for Hospital Medication Reminder System

Usage:
    python main.py init        # Initialize database
    python main.py add-data    # Add sample data
    python main.py test        # Test Twilio SMS
    python main.py run         # Start reminder engine
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def show_help():
    """Display help message."""
    print("""
╔════════════════════════════════════════════════════════════╗
║   Hospital Medication Reminder System - Main Interface    ║
╚════════════════════════════════════════════════════════════╝

Usage:
    python main.py <command>

Commands:
    init        Initialize database (run this first!)
    add-data    Add sample patient and medication data
    test        Test Twilio SMS sending
    run         Start the medication reminder engine
    help        Show this help message

Examples:
    python main.py init
    python main.py add-data
    python main.py test
    python main.py run

For more information, see docs/SETUP_GUIDE.md
""")

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        show_help()
        return 1
    
    command = sys.argv[1].lower()
    
    try:
        if command == "init":
            from scripts.init_db import main as init_db_main
            return init_db_main()
        
        elif command == "add-data":
            from scripts.add_data import add_sample_data
            return add_sample_data()
        
        elif command == "test":
            from scripts.test_twilio import test_sms
            return test_sms()
        
        elif command == "run":
            from src.reminder_engine import run_reminder_engine
            return run_reminder_engine()
        
        elif command == "help":
            show_help()
            return 0
        
        else:
            print(f"Error: Unknown command '{command}'")
            print("\nUse 'python main.py help' for available commands.")
            return 1
            
    except ImportError as e:
        print(f"Error: Missing module - {e}")
        print("Run: pip install -r requirements.txt")
        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
