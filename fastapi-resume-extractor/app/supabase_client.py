import os
from dotenv import load_dotenv
load_dotenv()

from datetime import datetime
from supabase import create_client

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
BUCKET = os.getenv("SUPABASE_BUCKET", "resumes")
TABLE = os.getenv("SUPABASE_METADATA_TABLE", "files")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


async def upload_file_to_supabase(file_bytes, file_name, content_type):
    path = f"{datetime.utcnow().strftime('%Y/%m/%d')}/{file_name}"

    supabase.storage.from_(BUCKET).upload(path, file_bytes, content_type=content_type)
    public_url = supabase.storage.from_(BUCKET).get_public_url(path)

    metadata = {
        "file_name": file_name,
        "path": path,
        "public_url": public_url,
        "uploaded_at": datetime.utcnow().isoformat(),
        "content_type": content_type,
    }

    record = supabase.table(TABLE).insert(metadata).execute()
    metadata["id"] = record.data[0]["id"]
    return metadata
