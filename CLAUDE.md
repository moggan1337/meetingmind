# MeetingMind - Claude Code Instructions

## Project Overview
MeetingMind is a FastAPI-based meeting summarization service that extracts action items, decisions, and key topics from transcript text.

## Architecture
- Single FastAPI application (`src/main.py`)
- REST API with endpoints for summarization and file upload
- Pydantic models for request/response validation
- CORS middleware enabled for cross-origin requests

## Key Files
- `src/main.py` - Main application with all endpoints
- `requirements.txt` - Python dependencies

## Commands
```bash
# Run server
python -m uvicorn src.main:app --reload

# Run tests (if added)
pytest

# Type check
mypy src/
```

## Code Style
- Use type hints for all function parameters
- Pydantic models for structured data
- async/await for I/O operations
- Proper HTTP status codes for errors

## Environment Variables
- `PORT` - Server port (default: 8000)
