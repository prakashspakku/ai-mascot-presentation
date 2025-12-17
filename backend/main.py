
from fastapi import FastAPI
from pydantic import BaseModel
import pyttsx3

app = FastAPI()
engine = pyttsx3.init()

class Request(BaseModel):
    topic: str

@app.post("/generate")
def generate(req: Request):
    script = f"Hello everyone. Today we will discuss {req.topic}."
    engine.save_to_file(script, "speech.wav")
    engine.runAndWait()
    return {"status": "ok", "script": script}
