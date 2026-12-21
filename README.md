# Job Match Assistant

A Python tool that finds AI/GenAI jobs, ranks them against my resume,
drafts tailored cover letters, and tracks my applications.

## What it does
- Fetches job listings from the Adzuna API and stores them in SQLite
- Ranks jobs by skill match and by embedding similarity (sentence-transformers)
- Generates cover letters and skill-gap notes with the Gemini API
- Tracks applications with SQL (JOINs between jobs and applications)
- Serves matches and applications through a FastAPI REST API
- Runs in Docker

## Tech stack
Python, SQLite, FastAPI, Docker, sentence-transformers, Gemini API

## Run it locally
    pip install -r requirements.txt
    # add ADZUNA_APP_ID, ADZUNA_APP_KEY, GEMINI_API_KEY to a .env file
    python run.py
    uvicorn main:app --reload

## Run with Docker
    docker build -t job-match-assistant .
    docker run -p 8000:8000 -v ${PWD}/jobs.db:/app/jobs.db job-match-assistant

## What I learned
- SQL: I used JOINs to link a jobs table and an applications table, so the tracker shows titles and companies instead of raw ids.
- LLM APIs: Gemini's answer got cut off mid-sentence. I found it had hit the token limit, so I raised max_output_tokens and added a finish-reason check.
- Docker: my build failed because a COPY line had no destination. I learned how each Dockerfile line works and fixed it.

Job data provided by Adzuna.