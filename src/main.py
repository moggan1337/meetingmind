"""
MeetingMind - FastAPI Meeting Summarizer
Summarize meetings from transcripts, extract action items, and key decisions.
"""
import os
from datetime import datetime
from typing import Optional
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="MeetingMind", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MeetingSummary(BaseModel):
    meeting_id: str
    title: str
    date: str
    duration_minutes: Optional[int]
    summary: str
    action_items: list[str]
    decisions: list[str]
    participants: list[str]
    key_topics: list[str]


class TranscriptInput(BaseModel):
    text: str
    title: Optional[str] = "Untitled Meeting"
    participants: Optional[list[str]] = []


def parse_transcript(text: str) -> dict:
    """Parse raw transcript text into structured data."""
    lines = text.strip().split("\n")
    
    summary_parts = []
    action_items = []
    decisions = []
    key_topics = set()
    
    keywords_action = ["action", "todo", "task", "will", "should", "need to", "must"]
    keywords_decision = ["decided", "agreed", "concluded", "resolved", "will"]
    
    for line in lines:
        line_lower = line.lower()
        
        if any(k in line_lower for k in ["discussed", "talked about", "covered", "reviewed"]):
            summary_parts.append(line.strip())
            
        if any(k in line_lower for k in keywords_action):
            cleaned = line.strip().lstrip("-*").strip()
            if cleaned and len(cleaned) > 10:
                action_items.append(cleaned)
                
        if any(k in line_lower for k in keywords_decision):
            cleaned = line.strip().lstrip("-*").strip()
            if cleaned and len(cleaned) > 10:
                decisions.append(cleaned)
                
        words = line.split()
        if len(words) > 3:
            key_topics.add(words[-1].rstrip(".,!?"))
    
    summary = " ".join(summary_parts[:5]) if summary_parts else "Meeting discussed various topics."
    
    return {
        "summary": summary,
        "action_items": action_items[:10],
        "decisions": decisions[:5],
        "key_topics": list(key_topics)[:10]
    }


@app.get("/")
async def root():
    return {"message": "MeetingMind API - Meeting Summarizer", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}


@app.post("/summarize", response_model=MeetingSummary)
async def summarize_meeting(input: TranscriptInput):
    """Summarize a meeting from transcript text."""
    if not input.text.strip():
        raise HTTPException(status_code=400, detail="Transcript text cannot be empty")
    
    parsed = parse_transcript(input.text)
    meeting_id = f"meeting_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
    
    return MeetingSummary(
        meeting_id=meeting_id,
        title=input.title,
        date=datetime.utcnow().isoformat(),
        duration_minutes=None,
        summary=parsed["summary"],
        action_items=parsed["action_items"],
        decisions=parsed["decisions"],
        participants=input.participants,
        key_topics=parsed["key_topics"]
    )


@app.post("/upload")
async def upload_transcript(file: UploadFile = File(...)):
    """Upload and process a transcript file."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    content = await file.read()
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be UTF-8 encoded")
    
    parsed = parse_transcript(text)
    meeting_id = f"meeting_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
    
    return MeetingSummary(
        meeting_id=meeting_id,
        title=file.filename.replace(".txt", ""),
        date=datetime.utcnow().isoformat(),
        duration_minutes=None,
        summary=parsed["summary"],
        action_items=parsed["action_items"],
        decisions=parsed["decisions"],
        participants=[],
        key_topics=parsed["key_topics"]
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
