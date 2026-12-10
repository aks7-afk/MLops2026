# Personal AI Agent - College Demo

A multi-skill AI agent that orchestrates various capabilities including:
- 🎬 **YouTube Video Generation** - Create vertical videos from text prompts
- 📧 **Email Management** - Send and draft emails
- ⏰ **Reminders & Deadlines** - Create time-based reminders

Built for college event demo. Currently uses mock APIs for quick demonstration. Ready to integrate with real APIs (Runway, YouTube Data API, Gmail) by updating credentials.

---

## Quick Start

### Installation

```bash
# Clone or navigate to project directory
cd MLops2026

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Usage

#### YouTube Video Generation (Main Feature ⭐)

Generate a video from a text prompt and post to YouTube Shorts:

```bash
python main.py --prompt "Create a motivational video about overcoming challenges"
```

**Output:**
```
✅ Video generated: video_abc123.mp4
📤 Posted to YouTube Shorts
🔗 https://youtube.com/shorts/abc123
```

#### Create Reminder

```bash
python main.py --skill reminder --message "Review Python project" --time "2h"
```

**Time formats:**
- `2h` - in 2 hours
- `30m` - in 30 minutes
- `1d` - in 1 day

#### Send Email

```bash
python main.py --skill email --to "professor@university.com" --subject "Project Submission" --message "Here is my project submission"
```

#### List All Capabilities

```bash
python main.py --skill list
```

---

## Architecture

```
┌─────────────────────────────────┐
│   CLI Interface (main.py)       │
│   "Create a video about..."     │
└──────────────┬──────────────────┘
               │
        ┌──────▼─────┐
        │ Orchestrator│ (routes requests)
        └──────┬──────┘
               │
      ┌────────┼─────────┬─────────┐
      ▼        ▼         ▼         ▼
   YouTube   Email   Reminder   Other
   Skill     Skill   Skill      Skills
```

### Modules

1. **main.py** - Entry point & CLI interface
2. **orchestrator.py** - Main agent that routes requests to skills
3. **youtube_skill.py** - Video generation and YouTube posting
4. **email_skill.py** - Email sending and management
5. **reminder_skill.py** - Reminder and deadline tracking

---

## Project Structure

```
MLops2026/
├── main.py                 # Entry point
├── orchestrator.py         # Main orchestrator
├── youtube_skill.py        # YouTube video generation
├── email_skill.py          # Email management
├── reminder_skill.py       # Reminders
├── requirements.txt        # Dependencies
├── README.md              # This file
├── generated_videos/      # Generated video metadata
├── email_logs/           # Email logs
└── reminders/            # Reminder logs
```

---

## For College Demo Tomorrow

### Demo Script (5-10 minutes)

1. **Show the capabilities:**
   ```bash
   python main.py --skill list
   ```

2. **Demo YouTube video generation:**
   ```bash
   python main.py --prompt "Create a video about artificial intelligence and its future"
   ```
   
   Show the output showing video generated and posted to YouTube.

3. **Demo reminder:**
   ```bash
   python main.py --skill reminder --message "Follow up on project evaluation" --time "2h"
   ```

4. **Demo email:**
   ```bash
   python main.py --skill email --to "professor@university.edu" --subject "College Project Submission" --message "Here is my AI agent project"
   ```

5. **Show architecture diagram** and explain how skills are orchestrated.

---

## Real API Integration (After Demo)

### YouTube Setup
1. Get YouTube Data API v3 credentials from Google Cloud Console
2. Set `YOUTUBE_API_KEY` in `.env` file
3. Update `youtube_skill.py` to use real API calls

### Email Setup
1. Get Gmail API credentials
2. Set `GMAIL_CREDENTIALS` in `.env` file
3. Update `email_skill.py` to use Gmail API

### Video Generation Setup
1. Sign up for Runway AI, D-ID, or similar service
2. Get API key from their dashboard
3. Set `RUNWAY_API_KEY` or `VIDEO_API_KEY` in `.env` file
4. Update `youtube_skill.py` to call real video generation API

### Configuration

Create `.env` file:
```
YOUTUBE_API_KEY=your_youtube_key_here
GMAIL_CREDENTIALS=path/to/credentials.json
RUNWAY_API_KEY=your_runway_key_here
```

---

## Future Enhancements

- [ ] Real YouTube API integration
- [ ] Gmail API integration
- [ ] Runway AI video generation
- [ ] Slack bot interface
- [ ] Web dashboard
- [ ] Database for storing tasks and history
- [ ] Advanced scheduling (cron jobs)
- [ ] Multi-platform social media posting
- [ ] AI-powered email draft suggestions

---

## Troubleshooting

**Q: Command not found**
- Make sure you're in the MLops2026 directory
- Verify Python 3.9+ is installed: `python --version`

**Q: Module not found error**
- Try: `python -m main` instead of `python main.py`

**Q: Real APIs not working**
- Check your `.env` file has correct credentials
- Verify API keys are still valid

---

## Demo Tips for College Event

1. **Start simple**: Show YouTube video generation first
2. **Build excitement**: Play generated video in real time
3. **Show orchestration**: Mention all 3 skills working together
4. **Be prepared for questions**: Have answers ready about:
   - How it recognizes intents
   - How to add more skills
   - Future integration with real APIs
5. **Have backup**: Screenshot successful results in case of network issues

---

## For Further Development

To add more skills, create a new skill class following the pattern:

```python
class NewSkill:
    def __init__(self, verbose=False):
        pass
    
    def do_something(self, params):
        # Implement skill
        pass
```

Then add to orchestrator and main.py!

---

**Created for MLops College Event Demo**
**Status: Ready for demonstration**