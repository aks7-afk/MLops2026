"""
Web Interface for Personal AI Agent Orchestrator
Run on localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from real_orchestrator import RealOrchestrator
import os
import json

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Global orchestrator
orchestrator = None

def init_orchestrator():
    """Initialize orchestrator with Claude API"""
    global orchestrator
    try:
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            return False, "ANTHROPIC_API_KEY not set"
        orchestrator = RealOrchestrator(api_key)
        return True, "Orchestrator ready"
    except Exception as e:
        return False, str(e)

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/status')
def status():
    """Check system status"""
    global orchestrator
    if orchestrator:
        return jsonify({
            "status": "ready",
            "model": orchestrator.model,
            "tasks_completed": len(orchestrator.task_history)
        })
    return jsonify({"status": "not_initialized"}), 503

@app.route('/api/orchestrate', methods=['POST'])
def orchestrate():
    """Run orchestrator with user request"""
    global orchestrator

    if not orchestrator:
        return jsonify({"error": "Orchestrator not initialized"}), 503

    try:
        data = request.json
        user_request = data.get('request', '')
        platforms = data.get('platforms', ['youtube', 'instagram', 'linkedin'])
        dry_run = data.get('dry_run', True)

        if not user_request:
            return jsonify({"error": "Request is required"}), 400

        # Run orchestrator
        result = orchestrator.orchestrate(
            user_request=user_request,
            platforms=platforms,
            dry_run=dry_run
        )

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/mock-demo', methods=['GET'])
def mock_demo():
    """Run mock demo without real API"""
    try:
        result = {
            "success": True,
            "plan": {
                "platforms": ["youtube", "instagram", "linkedin"],
                "content_type": "video",
                "steps": ["Analyze", "Generate", "Optimize", "Post"]
            },
            "generated_content": "🎬 AI-powered automation is transforming industries. Here's what you need to know about the future of work...",
            "posts": [
                {
                    "platform": "youtube",
                    "status": "posted_dry_run",
                    "url": "https://youtube.com/shorts/abc123",
                    "title": "The Future of AI and Automation"
                },
                {
                    "platform": "instagram",
                    "status": "posted_dry_run",
                    "url": "https://instagram.com/p/def456",
                    "caption": "🚀 AI is here to stay. 5 things you need to know..."
                },
                {
                    "platform": "linkedin",
                    "status": "posted_dry_run",
                    "url": "https://linkedin.com/feed/update/urn:li:activity:ghi789",
                    "text": "The intersection of AI and business is creating unprecedented opportunities..."
                }
            ],
            "timestamp": "2024-12-10T19:30:00"
        }
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/skills')
def list_skills():
    """List available skills"""
    skills = {
        "youtube": [
            "yt-script", "yt-package", "yt-edit", "yt-comment",
            "yt-plan", "yt-viral", "yt-retention", "yt-shorts",
            "yt-seo", "yt-chapters", "yt-audit"
        ],
        "instagram": [
            "ig-audit", "ig-caption", "ig-carousel", "ig-comment",
            "ig-dm", "ig-human", "ig-plan", "ig-profile",
            "ig-reel", "ig-reply", "ig-repurpose", "ig-story", "ig-viral"
        ],
        "linkedin": [
            "li-audit", "li-carousel", "li-comment", "li-dm",
            "li-human", "li-inbox", "li-plan", "li-post",
            "li-profile", "li-reply", "li-repurpose"
        ]
    }
    return jsonify(skills)

@app.route('/api/history')
def get_history():
    """Get task history"""
    global orchestrator
    if not orchestrator:
        return jsonify({"history": []})

    return jsonify({"history": orchestrator.task_history})

if __name__ == '__main__':
    success, msg = init_orchestrator()

    print("="*60)
    print("🌐 Personal AI Agent - Web Interface")
    print("="*60)
    print(f"Status: {msg}")

    if success:
        print("✅ Ready for requests")
    else:
        print("⚠️  Running in MOCK mode (no ANTHROPIC_API_KEY)")

    print("\n🚀 Starting Flask server...")
    print("📍 http://localhost:5000")
    print("\nPress CTRL+C to stop")
    print("="*60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
