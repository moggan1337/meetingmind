# MeetingMind

FastAPI-powered meeting summarizer that extracts action items, decisions, and key topics from meeting transcripts.

## About

MeetingMind helps teams save time by automatically summarizing meeting transcripts into actionable insights. It parses raw transcript text and identifies action items, decisions made, and key discussion topics.

## Features

- **Transcript Summarization**: Parse meeting transcripts and extract structured summaries
- **Action Item Extraction**: Identify tasks and action items mentioned in meetings
- **Decision Tracking**: Capture key decisions made during discussions
- **Topic Detection**: Extract main topics and keywords from conversations
- **File Upload**: Support for uploading .txt transcript files
- **RESTful API**: FastAPI-based API for easy integration

## Install

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Start the server

```bash
python -m uvicorn src.main:app --reload --port 8000
```

### API Endpoints

#### Health Check
```bash
curl http://localhost:8000/health
```

#### Summarize Transcript (JSON)
```bash
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "We discussed the new feature. John will implement the API. Jane should update the docs. We decided to use Python.",
    "title": "Sprint Planning",
    "participants": ["John", "Jane"]
  }'
```

#### Upload Transcript File
```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@meeting.txt"
```

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
meetingmind/
├── src/
│   └── main.py          # FastAPI application
├── requirements.txt
├── README.md
└── CLAUDE.md
```
