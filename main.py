#!/usr/bin/env python3
"""
Personal AI Agent - College Demo
YouTube Video Generation & Multi-Skill Orchestration
"""

import argparse
import sys
from orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(
        description="Personal AI Agent - Generate videos and manage tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --prompt "Create a video about Python tips"
  python main.py --prompt "Create motivational video" --skill youtube
  python main.py --skill reminder --message "Review project" --time "2h"
  python main.py --skill email --to "professor@university.com" --subject "Project submission"
        """
    )

    parser.add_argument('--prompt', help='Text prompt for video generation')
    parser.add_argument('--skill', default='youtube', choices=['youtube', 'reminder', 'email', 'list'],
                       help='Which skill to use (default: youtube)')
    parser.add_argument('--message', help='Message for reminder or email body')
    parser.add_argument('--time', help='Time for reminder (e.g., 2h, 30m)')
    parser.add_argument('--to', help='Email recipient')
    parser.add_argument('--subject', help='Email subject')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')

    args = parser.parse_args()

    # Initialize orchestrator
    agent = Orchestrator(verbose=args.verbose)

    # Route to appropriate skill
    if args.skill == 'youtube':
        if not args.prompt:
            print("❌ Error: --prompt required for YouTube skill")
            print("Usage: python main.py --prompt \"Create a video about...\"")
            sys.exit(1)
        agent.create_youtube_video(args.prompt)

    elif args.skill == 'reminder':
        if not args.message:
            print("❌ Error: --message required for reminder")
            print("Usage: python main.py --skill reminder --message \"Task\" --time \"2h\"")
            sys.exit(1)
        agent.create_reminder(args.message, args.time or "1h")

    elif args.skill == 'email':
        if not args.to or not args.subject:
            print("❌ Error: --to and --subject required for email")
            print("Usage: python main.py --skill email --to \"user@email.com\" --subject \"Subject\" --message \"Body\"")
            sys.exit(1)
        agent.send_email(args.to, args.subject, args.message or "")

    elif args.skill == 'list':
        agent.list_capabilities()

if __name__ == '__main__':
    main()
