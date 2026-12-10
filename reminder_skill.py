"""
Reminder Skill - Create reminders and track deadlines
"""

import uuid
import json
from datetime import datetime, timedelta
from pathlib import Path

class ReminderSkill:
    """Reminder & Deadline Management"""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.reminders = []
        self.output_dir = Path("./reminders")
        self.output_dir.mkdir(exist_ok=True)

        if verbose:
            print("[REMINDER] Skill initialized. Ready to create reminders.")

    def parse_time(self, time_str):
        """Parse time string like '2h', '30m' into datetime"""

        try:
            if time_str.endswith('h'):
                hours = int(time_str[:-1])
                return datetime.now() + timedelta(hours=hours)
            elif time_str.endswith('m'):
                minutes = int(time_str[:-1])
                return datetime.now() + timedelta(minutes=minutes)
            elif time_str.endswith('d'):
                days = int(time_str[:-1])
                return datetime.now() + timedelta(days=days)
            else:
                return datetime.now() + timedelta(hours=1)  # Default 1 hour
        except:
            return datetime.now() + timedelta(hours=1)

    def create_reminder(self, message, time_str):
        """Create a reminder"""

        print("⏰ Creating reminder...")
        print(f"   Message: {message}")
        print(f"   When: {time_str}")

        reminder_id = str(uuid.uuid4())[:8]
        remind_time = self.parse_time(time_str)

        # Mock reminder creation
        print("   ⏳ Setting up reminder...")

        reminder_data = {
            'reminder_id': reminder_id,
            'message': message,
            'created_at': datetime.now().isoformat(),
            'remind_at': remind_time.isoformat(),
            'status': 'active'
        }

        # Log reminder
        log_file = self.output_dir / f"reminder_{reminder_id}.json"
        with open(log_file, 'w') as f:
            json.dump(reminder_data, f, indent=2)

        self.reminders.append(reminder_data)

        time_diff = remind_time - datetime.now()
        human_time = f"in {int(time_diff.total_seconds() / 3600)} hours"

        print(f"   ✅ Reminder created successfully!")
        print(f"      Reminder ID: {reminder_id}")
        print(f"      Remind me: {human_time}")
        print(f"      Message: {message}")

        return {
            'success': True,
            'reminder_id': reminder_id,
            'remind_at': remind_time.isoformat(),
            'status': 'active'
        }

    def list_reminders(self):
        """List all active reminders"""
        print(f"\n⏰ Active Reminders ({len(self.reminders)}):")
        for reminder in self.reminders:
            print(f"   - {reminder['message']}")
            print(f"     Remind at: {reminder['remind_at']}")
            print(f"     Status: {reminder['status']}")
