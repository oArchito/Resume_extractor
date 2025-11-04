# 📄 Resume Extractor Web Application

A simple Resume Extraction System that allows uploading PDF resumes and automatically extracts:

- Candidate Name  
- Email  
- Phone  
- Skills  
- Years of Experience  
- Resume text snippet  
- Stores uploaded resumes as files

Built using **FastAPI + Vanilla HTML/JS** with JSON storage.

---

## 🚀 Features

| Feature | Description |
|--------|------------|
📎 Resume Upload | Upload PDF/DOC files  
🧠 Auto Resume Parsing | Extract candidate info using regex  
📂 File Storage | Saves resume files locally  
💾 Local JSON Database | Stores candidate data  
🌐 REST API | `/upload`, `/candidates`, `/candidate/{id}`  
🔒 Environment Support | `.env` variables included  
⚡ FastAPI | Fast and minimal backend  

---

## 🛠️ Tech Stack

| Component | Technology |
|----------|-----------|
Backend | FastAPI, Python  
Frontend | HTML + JavaScript (Fetch API)  
Library | PyPDF2  
Server | Uvicorn  
Storage | JSON file + uploads folder  

---

## 📁 Project Structure

fastapi-resume-extractor/
│── backend/
│ ├── app/
│ │ ├── main.py
│ │ ├── utils.py
│ │ ├── uploads/ # uploaded resumes
│ ├── database.json
│ ├── requirements.txt
│ ├── .env.example
│
│── frontend/
│ ├── upload.html
│ ├── candidates.html
│ ├── candidate.html
│
└── README.md


---

## ⚙️ Setup Instructions

### ✅ 1. Create Virtual Environment

```bash
cd backend
python -m venv .venv

.\.venv\Scripts\activate

▶️ Run Server
uvicorn app.main:app --reload


Backend URL:

http://127.0.0.1:8000

🌍 Environment Variables

Inside backend, create .env:

UPLOAD_DIR=app/uploads
MODEL_NAME=local-parser
OPENAI_API_KEY=your_key_if_using_AI


For this project submission AI key not required.
.env.example is included instead of real .env.

📡 API Endpoints
Method	Endpoint	Description
POST	/upload	Upload resume file (PDF/DOC/DOCX)
GET	/candidates	Get all stored candidates
GET	/candidate/{id}	Get candidate details

✅ Upload requires form-data key: file

🧪 Sample Request (POST /upload)
cURL
curl -X POST -F "file=@resume.pdf" http://127.0.0.1:8000/upload

Response
{
  "message": "Resume uploaded & processed ✅",
  "candidate_id": "12345",
  "resume_url": "/uploads/file123.pdf"
}

📎 Frontend Pages
Page	Purpose
upload.html	Upload resume
candidates.html	List all candidates
candidate.html	View candidate details

Frontend uses simple JS fetch API & connects to backend.

📷 Screenshots (Add in repo)

Place inside /screenshots/

✅ Upload Page

✅ Candidates List

✅ Candidate Details

✅ Server Running

Insert like:

![Upload Screen](screenshots/upload.png)

📦 requirements.txt
fastapi
uvicorn
PyPDF2
python-multipart
pydantic
pdfminer.six
python-dotenv
