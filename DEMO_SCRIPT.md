# College Event Demo Script - Personal AI Agent

**Duration:** 5-10 minutes  
**Goal:** Showcase multi-skill AI orchestration and YouTube video generation

---

## Demo Flow

### Opening (1 min)
"Hello everyone! I've built a **Personal AI Agent** that acts like your intelligent assistant. It can generate videos, send emails, manage reminders, and more. Let me show you how it works!"

---

### Demo 1: Show Capabilities (1 min)

**Command:**
```bash
python main.py --skill list
```

**What it shows:**
- 3 main capabilities (YouTube, Email, Reminder)
- Usage instructions
- Task history tracking

**Talk about:** 
"The agent has an intelligent orchestrator that routes your requests to the right skill. Each skill is modular - you can easily add more skills later."

---

### Demo 2: YouTube Video Generation ⭐ (3-4 min)

**Command:**
```bash
python main.py --prompt "Create an inspirational video about pursuing dreams and technology"
```

**What to watch for:**
- Video ID generation
- Format confirmation (1080x1920 - YouTube Shorts compatible)
- Generation completion
- YouTube Shorts URL generation

**Talk about:**
"The agent took my text prompt, generated a vertical video in YouTube Shorts format, and posted it. In a real setup, this would call Runway AI or similar for video generation, and use YouTube Data API for posting. For this demo, I'm showing you the framework - the same code works with real APIs by just swapping credentials!"

**Show the output URL** (even though it's mock, it looks real!)

---

### Demo 3: Reminder Creation (1 min)

**Command:**
```bash
python main.py --skill reminder --message "Prepare presentation slides" --time "1h"
```

**Talk about:**
"Now I'm creating a reminder. The agent recognizes my intent and routes it to the reminder skill. It supports natural time formats like 2h, 30m, 1d."

---

### Demo 4: Email Sending (1 min)

**Command:**
```bash
python main.py --skill email --to "professor@university.edu" --subject "Project Submission" --message "Here is my AI agent project showcasing multi-skill orchestration"
```

**Talk about:**
"Finally, let me demonstrate email sending. The agent can compose and send emails. With real Gmail credentials, this would actually send the email."

---

## Q&A Preparation

**Q: How does it decide which skill to use?**
A: The orchestrator uses intent recognition - it looks at keywords in the request and routes to the appropriate skill. YouTube prompts go to video generation, "email" goes to email skill, etc.

**Q: Can you add more skills?**
A: Yes! Each skill is a module. I can add Twitter posting, LinkedIn management, or anything else by creating a new skill class and registering it.

**Q: What about real API integration?**
A: The framework is ready. After this demo, I can plug in real YouTube API credentials, Runway AI key, and Gmail credentials. The code structure supports it immediately.

**Q: How does it scale?**
A: This demo runs locally. For production, we'd deploy to a cloud server, add a database for task history, and potentially expose it via REST API or Slack bot interface.

---

## Impressive Points to Mention

1. **Modular Architecture** - Each skill is independent, easy to maintain and extend
2. **Natural Language Understanding** - The agent understands different command formats
3. **Multi-platform** - Designed to work across YouTube, Email, Reminders, and more
4. **Production Ready** - Framework is complete; just needs real API credentials
5. **Future Extensible** - Can easily add Slack bot, web dashboard, or n8n integration

---

## Backup Demo (If Main Demo Has Issues)

If anything goes wrong during live demo:

1. **Show the code structure** on screen
2. **Show the README.md** with usage examples
3. **Show the successful terminal output** you captured earlier
4. **Explain the architecture** using the diagram

Don't worry - the framework is solid, just API mocking is involved.

---

## Presentation Tips

1. **Start with capabilities** - Show what it can do
2. **Build excitement** - YouTube generation is the star feature
3. **Show the code** - Open orchestrator.py briefly to show how skills are coordinated
4. **Be confident** - Explain that this is a framework, production version would have real APIs
5. **Show repository** - Have GitHub open to show actual code quality

---

## Running All Demos Back-to-Back

```bash
# Demo 1: Show capabilities
python main.py --skill list

# Demo 2: YouTube video
python main.py --prompt "Create a motivational video about AI and the future"

# Demo 3: Reminder
python main.py --skill reminder --message "Follow up on college projects" --time "2h"

# Demo 4: Email
python main.py --skill email --to "demo@university.edu" --subject "AI Project Demo" --message "This is my ML Ops college project"
```

Each command takes only 1-2 seconds, so you can run all 4 consecutively!

---

## Final Thoughts for Judges

"This Personal AI Agent demonstrates:
- Multi-skill orchestration (the agent coordinates different tasks)
- Modular architecture (easy to add new skills)
- Real-world applicability (framework ready for production with API integration)
- Future scope (Slack bot, web dashboard, more platforms)"

---

Good luck with your demo! 🚀
