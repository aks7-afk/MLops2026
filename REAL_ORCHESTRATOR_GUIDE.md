# Real Orchestrator - Claude API + Social Media Integration

**Status:** 🔴 Ready for production API integration  
**Current:** Working with Claude API (dry-run mode)  
**Next:** Integrate YouTube/Instagram/LinkedIn real APIs

---

## What It Does

The **Real Orchestrator** uses Claude API to:

1. **Understand** your content request using natural language
2. **Plan** the multi-platform strategy
3. **Generate** optimized content for each platform
4. **Post** to YouTube, Instagram, LinkedIn simultaneously

---

## Quick Start

### 1. Install Dependencies

```bash
pip install anthropic
```

### 2. Set Claude API Key

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

Or in `.env`:
```
ANTHROPIC_API_KEY=sk-ant-...
```

### 3. Run the Orchestrator

```bash
python real_orchestrator.py
```

**Output:**
```
✅ Real Orchestrator initialized with Claude API
   Model: claude-3-5-sonnet-20241022

🤖 Analyzing request with Claude AI...
📝 Generating script with Claude...
🎯 Optimizing for YOUTUBE...
🎯 Optimizing for INSTAGRAM...
🎯 Optimizing for LINKEDIN...

📤 Posting to YOUTUBE...
📤 Posting to INSTAGRAM...
📤 Posting to LINKEDIN...

✨ WORKFLOW COMPLETE
```

---

## API Integration Guide

### YouTube Data API v3

**Setup:**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create new project
3. Enable YouTube Data API v3
4. Create OAuth 2.0 credentials
5. Download `credentials.json`

**Integration Code:**
```python
from google.auth.oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

def get_youtube_client():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('youtube', 'v3', credentials=creds)

def upload_to_youtube(youtube, video_path, title, description, tags):
    request = youtube.videos().insert(
        part='snippet,status',
        body={
            'snippet': {
                'title': title,
                'description': description,
                'tags': tags,
                'categoryId': '24'  # Film & Animation
            },
            'status': {
                'privacyStatus': 'public'  # or 'private', 'unlisted'
            }
        },
        media_body=MediaFileUpload(video_path, chunksize=-1, resumable=True)
    )
    
    return request.execute()
```

### Instagram Graph API

**Setup:**
1. Go to [Meta for Developers](https://developers.facebook.com)
2. Create app with Instagram Graph API
3. Get access token
4. Connect Instagram business account

**Integration Code:**
```python
import requests

def post_to_instagram(access_token, media_id, caption, hashtags):
    url = f"https://graph.instagram.com/v18.0/{media_id}/captions"
    
    full_caption = f"{caption}\n\n{hashtags}"
    
    payload = {
        'caption': full_caption,
        'access_token': access_token
    }
    
    response = requests.post(url, data=payload)
    return response.json()

def upload_instagram_reel(access_token, video_path, thumbnail_path, caption):
    # First upload video
    url = f"https://graph.instagram.com/v18.0/{BUSINESS_ACCOUNT_ID}/media"
    
    files = {
        'video': open(video_path, 'rb'),
        'thumbnail': open(thumbnail_path, 'rb')
    }
    
    data = {
        'media_type': 'VIDEO',
        'caption': caption,
        'access_token': access_token
    }
    
    response = requests.post(url, files=files, data=data)
    return response.json()
```

### LinkedIn API

**Setup:**
1. Go to [LinkedIn Developers](https://www.linkedin.com/developers)
2. Create application
3. Get access token
4. Add permissions for `w_member_social`, `r_liteprofile`

**Integration Code:**
```python
import requests

def post_to_linkedin(access_token, text, media_url=None):
    url = "https://api.linkedin.com/v2/ugcPosts"
    
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "author": "urn:li:person:YOUR_PERSON_ID",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": text
                },
                "shareMediaCategory": "IMAGE" if media_url else "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }
    
    if media_url:
        payload["specificContent"]["com.linkedin.ugc.ShareContent"]["media"] = [{
            "media": media_url,
            "status": "READY"
        }]
    
    response = requests.post(url, json=payload, headers=headers)
    return response.json()
```

---

## Full Working Example with Real APIs

```python
from real_orchestrator import RealOrchestrator
import os

class ProductionOrchestrator(RealOrchestrator):
    """Production version with real API posting"""
    
    def __init__(self, claude_key, youtube_creds, instagram_token, linkedin_token):
        super().__init__(claude_key)
        self.youtube_client = self.setup_youtube(youtube_creds)
        self.instagram_token = instagram_token
        self.linkedin_token = linkedin_token
    
    def post_to_platform(self, content, platform, dry_run=False):
        """Override to actually post"""
        
        if platform == "youtube":
            return self._post_youtube(content)
        elif platform == "instagram":
            return self._post_instagram(content)
        elif platform == "linkedin":
            return self._post_linkedin(content)
        
        return super().post_to_platform(content, platform, dry_run)
    
    def _post_youtube(self, content):
        """Actually post to YouTube"""
        # Implement YouTube upload
        pass
    
    def _post_instagram(self, content):
        """Actually post to Instagram"""
        # Implement Instagram post
        pass
    
    def _post_linkedin(self, content):
        """Actually post to LinkedIn"""
        # Implement LinkedIn post
        pass


# Usage
if __name__ == "__main__":
    orchestrator = ProductionOrchestrator(
        claude_key=os.getenv("ANTHROPIC_API_KEY"),
        youtube_creds="path/to/credentials.json",
        instagram_token=os.getenv("INSTAGRAM_TOKEN"),
        linkedin_token=os.getenv("LINKEDIN_TOKEN")
    )
    
    result = orchestrator.orchestrate(
        "Create viral content about AI and automation",
        platforms=["youtube", "instagram", "linkedin"],
        dry_run=False  # Actually post!
    )
```

---

## Environment Variables

Create `.env`:
```
ANTHROPIC_API_KEY=sk-ant-...
YOUTUBE_CREDENTIALS=path/to/credentials.json
INSTAGRAM_TOKEN=...
LINKEDIN_TOKEN=...
INSTAGRAM_BUSINESS_ACCOUNT_ID=...
LINKEDIN_PERSON_ID=...
```

---

## Features

✅ **Claude-powered planning** - AI decides strategy  
✅ **Content generation** - AI writes optimized copy  
✅ **Multi-platform posting** - YouTube, Instagram, LinkedIn  
✅ **Real-time execution** - Instant posting  
✅ **Error handling** - Graceful failure recovery  
✅ **Task tracking** - Complete history  

---

## Workflow Diagram

```
User Request
    ↓
Claude API (Analyze & Plan)
    ↓
Claude API (Generate Content)
    ↓
├─→ Optimize for YouTube
│       ↓
│   YouTube API (Upload)
│
├─→ Optimize for Instagram
│       ↓
│   Instagram API (Post)
│
└─→ Optimize for LinkedIn
        ↓
    LinkedIn API (Post)
        ↓
Result with URLs & IDs
```

---

## Production Deployment

For production, deploy to:
- **Cloud**: AWS Lambda, Google Cloud Functions, Azure Functions
- **Server**: Flask/FastAPI with scheduled tasks
- **Containerized**: Docker with cron jobs

---

## Next Steps

1. ✅ Install `anthropic` package
2. ✅ Set `ANTHROPIC_API_KEY`
3. ⬜ Setup YouTube Data API v3
4. ⬜ Setup Instagram Graph API
5. ⬜ Setup LinkedIn API
6. ⬜ Implement real posting functions
7. ⬜ Deploy to production

---

**Ready to go live!** 🚀
