import os
import requests
from dotenv import load_dotenv
from typing import Any, Dict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Cargar variables .env
load_dotenv()

# Variables Airtable
AIRTABLE_TOKEN = os.getenv("AIRTABLE_TOKEN")
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")
AIRTABLE_TABLE_NAME = os.getenv("AIRTABLE_TABLE_NAME")

print("TOKEN:", AIRTABLE_TOKEN)
print("BASE ID:", AIRTABLE_BASE_ID)
print("TABLE:", AIRTABLE_TABLE_NAME)

app = FastAPI()

# CORS para el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SurveySubmission(BaseModel):
    data: Dict[str, Any]

@app.get("/")
def root():
    return {"ok": True}

@app.post("/submit")
def submit_form(payload: SurveySubmission):
    print("PAYLOAD RECIBIDO:", payload.data)

    url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE_NAME}"
    print("URL:", url)

    headers = {
        "Authorization": f"Bearer {AIRTABLE_TOKEN}",
        "Content-Type": "application/json"
    }

    airtable_data = {
        "fields": payload.data
    }

    print("BODY A AIRTABLE:", airtable_data)

    response = requests.post(url, json=airtable_data, headers=headers)

    print("STATUS AIRTABLE:", response.status_code)
    print("RESPUESTA AIRTABLE:", response.text)

    return {
        "ok": response.ok,
        "status": response.status_code,
        "airtable": response.text
    }