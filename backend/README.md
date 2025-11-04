# FastAPI Resume Extractor

This project uploads resumes (.pdf/.docx), stores them in Supabase, extracts candidate info using Hugging Face API, and saves parsed data in MongoDB.

## Setup

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
