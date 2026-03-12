#!/usr/bin/env python3
"""
Run the Medication Reminder Engine

This script starts the medication reminder service.

Usage:
    python scripts/run_reminder.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.reminder_engine import run_reminder_engine

if __name__ == "__main__":
    sys.exit(run_reminder_engine())
