"""
Orchestrator - Routes requests to appropriate AI skills
Coordinates YouTube, Email, Reminders, and other capabilities
"""

import json
from datetime import datetime
from youtube_skill import YouTubeSkill
from email_skill import EmailSkill
from reminder_skill import ReminderSkill

class Orchestrator:
    """Main AI Agent Orchestrator"""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.youtube_skill = YouTubeSkill(verbose=verbose)
        self.email_skill = EmailSkill(verbose=verbose)
        self.reminder_skill = ReminderSkill(verbose=verbose)
        self.task_history = []

        if verbose:
            print("[ORCHESTRATOR] Initialized with 3 skills: YouTube, Email, Reminder")

    def create_youtube_video(self, prompt):
        """Generate and post YouTube video from prompt"""
        print("\n" + "="*60)
        print("🎬 YOUTUBE VIDEO GENERATION")
        print("="*60)
        print(f"📝 Prompt: {prompt}")
        print()

        # Call YouTube skill
        result = self.youtube_skill.generate_and_post(prompt)

        # Log to history
        self.task_history.append({
            'timestamp': datetime.now().isoformat(),
            'skill': 'youtube',
            'action': 'generate_video',
            'prompt': prompt,
            'result': result
        })

        return result

    def send_email(self, recipient, subject, body):
        """Send email"""
        print("\n" + "="*60)
        print("📧 EMAIL SENDING")
        print("="*60)
        print(f"To: {recipient}")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        print()

        result = self.email_skill.send_email(recipient, subject, body)

        self.task_history.append({
            'timestamp': datetime.now().isoformat(),
            'skill': 'email',
            'action': 'send_email',
            'recipient': recipient,
            'subject': subject,
            'result': result
        })

        return result

    def create_reminder(self, message, time_str):
        """Create reminder"""
        print("\n" + "="*60)
        print("⏰ REMINDER CREATION")
        print("="*60)
        print(f"Message: {message}")
        print(f"When: {time_str}")
        print()

        result = self.reminder_skill.create_reminder(message, time_str)

        self.task_history.append({
            'timestamp': datetime.now().isoformat(),
            'skill': 'reminder',
            'action': 'create_reminder',
            'message': message,
            'time': time_str,
            'result': result
        })

        return result

    def list_capabilities(self):
        """List all available capabilities"""
        print("\n" + "="*60)
        print("🤖 PERSONAL AI AGENT - CAPABILITIES")
        print("="*60)
        print("""
✅ YouTube Video Generation
   - Generate vertical videos from text prompts
   - Post to YouTube Shorts automatically
   Usage: python main.py --prompt "Create a video about..."

✅ Email Management
   - Send emails with custom subject and body
   - Draft and schedule emails
   Usage: python main.py --skill email --to "user@email.com" --subject "Subject"

✅ Reminders & Deadlines
   - Create time-based reminders
   - Track important deadlines
   Usage: python main.py --skill reminder --message "Task" --time "2h"

📊 Task History:
        """)

        if self.task_history:
            for i, task in enumerate(self.task_history, 1):
                print(f"   {i}. [{task['skill']}] {task['action']} at {task['timestamp']}")
        else:
            print("   No tasks executed yet")

        print("\n" + "="*60)
