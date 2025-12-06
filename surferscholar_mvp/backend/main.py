from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os
from .llm import generate_studypack, chat_reply

app = FastAPI(title='SurferScholar MVP - Backend')

class ChatRequest(BaseModel):
    message: str
    context_course_id: Optional[str] = None

@app.post('/api/v1/chat')
async def chat_endpoint(req: ChatRequest):
    # Returns a chat-style reply (uses llm stub)
    reply = chat_reply(req.message, req.context_course_id)
    return {'reply': reply}

@app.post('/api/v1/studypack/generate')
async def studypack_generate(source_text: str = Form(...)):
    # Generate a study pack from provided text
    pack = generate_studypack(source_text)
    return pack

@app.post('/api/v1/upload')
async def upload(file: UploadFile = File(...)):
    # Save uploaded file to /tmp and return basic metadata
    save_path = f'/tmp/{file.filename}'
    with open(save_path, 'wb') as f:
        content = await file.read()
        f.write(content)
    return {'filename': file.filename, 'size': len(content), 'path': save_path}

if __name__ == '__main__':
    uvicorn.run('backend.main:app', host='0.0.0.0', port=8000, reload=True)
