"""
Email Skill - Send emails and manage messages
Uses Gmail API (mock for demo, real with credentials)
"""

import uuid
import json
from datetime import datetime
from pathlib import Path

class EmailSkill:
    """Email Management"""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.gmail_credentials = "GMAIL_CREDENTIALS_PLACEHOLDER"  # Replace with real creds
        self.sent_emails = []
        self.output_dir = Path("./email_logs")
        self.output_dir.mkdir(exist_ok=True)

        if verbose:
            print("[EMAIL] Skill initialized. Ready to send emails.")

    def send_email(self, recipient, subject, body):
        """Send email"""

        print("📧 Sending email...")
        print(f"   To: {recipient}")
        print(f"   Subject: {subject}")

        email_id = str(uuid.uuid4())[:8]

        # Mock email sending
        print("   ⏳ Sending via Gmail API...")

        email_data = {
            'email_id': email_id,
            'recipient': recipient,
            'subject': subject,
            'body': body,
            'sent_at': datetime.now().isoformat(),
            'status': 'sent'
        }

        # Log email
        log_file = self.output_dir / f"email_{email_id}.json"
        with open(log_file, 'w') as f:
            json.dump(email_data, f, indent=2)

        self.sent_emails.append(email_data)

        print(f"   ✅ Email sent successfully!")
        print(f"      Email ID: {email_id}")
        print(f"      Recipient: {recipient}")

        return {
            'success': True,
            'email_id': email_id,
            'status': 'sent'
        }

    def draft_email(self, recipient, subject, body):
        """Draft email (don't send)"""

        print(f"📝 Drafting email to {recipient}...")

        draft_id = str(uuid.uuid4())[:8]

        draft_data = {
            'draft_id': draft_id,
            'recipient': recipient,
            'subject': subject,
            'body': body,
            'created_at': datetime.now().isoformat(),
            'status': 'draft'
        }

        return {
            'success': True,
            'draft_id': draft_id,
            'status': 'draft'
        }

    def list_sent_emails(self):
        """List all sent emails"""
        print(f"\n📬 Sent Emails ({len(self.sent_emails)}):")
        for email in self.sent_emails:
            print(f"   - To: {email['recipient']}")
            print(f"     Subject: {email['subject']}")
            print(f"     Sent: {email['sent_at']}")
