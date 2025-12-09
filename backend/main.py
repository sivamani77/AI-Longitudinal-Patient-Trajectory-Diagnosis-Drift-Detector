# backend/main.py

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Any, List
import datetime

# Relative imports from the project structure
from data.mock_db import add_record, get_records 
from core.detector import analyze_trajectory

# --- FastAPI Initialization ---
app = FastAPI(title="AI Longitudinal Detector API", version="1.0.0")

# Enable CORS for React frontend running on http://localhost:3000
origins = ["http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Type Definitions for Request Body (Simplified for MVP) ---
# Note: Pydantic models should be used for robust validation in a real app.
class PatientRecord(Dict):
    date: str
    diagnosis: str
    treatment: str
    outcome: str

# --- API Endpoints ---

@app.post("/api/patient/{patient_id}/record")
async def add_patient_record(patient_id: str, record: PatientRecord):
    """
    Adds a new historical record for a specific patient.
    """
    # Basic validation check for required fields (MVP level)
    required_keys = ['date', 'diagnosis', 'treatment', 'outcome']
    if not all(key in record for key in required_keys):
         raise HTTPException(status_code=400, detail="Missing required record fields: date, diagnosis, treatment, outcome.")
         
    add_record(patient_id, record)
    return {"message": f"Record added successfully for patient {patient_id}.", "record": record}

@app.get("/api/patient/{patient_id}/trajectory")
async def get_patient_trajectory(patient_id: str):
    """
    Retrieves all records and the AI prognosis stability report for the patient.
    """
    records = get_records(patient_id)
    report = analyze_trajectory(records)
    
    return {
        "patient_id": patient_id,
        "records": records,
        "report": report
    }

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "ok", "service": "AI Longitudinal Detector Backend"}