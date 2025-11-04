# backend/app/main.py
import os
import json
import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .utils import extract_text_from_pdf_bytes, parse_candidate_from_text

# App
app = FastAPI(title="Resume Extractor (simple)")

# CORS - add your frontend origin(s)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure uploads folder exists and expose it at /uploads
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(ROOT_DIR, "..", ".."))  # project root
UPLOAD_DIR = os.path.join(PROJECT_ROOT, "uploads")
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

# Mount uploads directory to serve files
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# Simple JSON DB file (in project root)
DB_FILE = os.path.join(PROJECT_ROOT, "database.json")
if not os.path.exists(DB_FILE):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)

def load_db():
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

@app.get("/")
def home():
    return {"message": "Backend is running!"}

@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    # Only PDF or docx allowed for now
    filename = file.filename or "resume"
    if not filename.lower().endswith((".pdf", ".docx", ".doc")):
        raise HTTPException(status_code=400, detail="Only .pdf, .docx or .doc allowed")

    # Read bytes
    contents = await file.read()

    # Create unique filename to avoid clashes
    unique_name = f"{uuid.uuid4().hex}_{filename.replace(' ', '_')}"
    save_path = os.path.join(UPLOAD_DIR, unique_name)

    # Save file to uploads directory
    try:
        with open(save_path, "wb") as f:
            f.write(contents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {e}")

    # Extract text for PDF
    extracted_text = ""
    if filename.lower().endswith(".pdf"):
        try:
            extracted_text = extract_text_from_pdf_bytes(contents)
        except Exception:
            extracted_text = ""
    else:
        # If docx support added later, call it here. For now leave empty.
        extracted_text = ""

    # Parse candidate fields
    parsed = parse_candidate_from_text(extracted_text)

    # Build candidate record
    candidate = {
        "id": str(uuid.uuid4()),
        "name": parsed.get("name"),
        "email": parsed.get("email"),
        "phone": parsed.get("phone"),
        "skills": parsed.get("skills"),
        "experience": parsed.get("experience_years"),
        # public path to file served by FastAPI
        "resume_path": f"/uploads/{unique_name}",
        "raw_text_snippet": parsed.get("raw_text_snippet"),
    }

    # Save to DB
    db = load_db()
    db.append(candidate)
    save_db(db)

    # Return created record id and resume URL (full URL can be built in front-end)
    return {"message": "success", "candidate_id": candidate["id"], "resume_url": candidate["resume_path"]}
