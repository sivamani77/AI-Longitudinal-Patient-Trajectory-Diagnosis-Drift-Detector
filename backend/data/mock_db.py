# backend/data/mock_db.py

from typing import Dict, List, Any

# Temporary storage: {patient_id: [record1, record2, ...]}
PATIENT_RECORDS: Dict[str, List[Dict[str, Any]]] = {}

def add_record(patient_id: str, record: dict):
    """
    Adds a new record to the patient's history and sorts by date.
    Assumes 'date' is present in the record and is comparable (e.g., ISO format string).
    """
    if patient_id not in PATIENT_RECORDS:
        PATIENT_RECORDS[patient_id] = []
        
    PATIENT_RECORDS[patient_id].append(record)
    
    # Keep records chronologically sorted
    # Note: For production, use actual date objects for reliable sorting.
    PATIENT_RECORDS[patient_id].sort(key=lambda x: x.get('date', '')) 

def get_records(patient_id: str) -> List[Dict[str, Any]]:
    """
    Retrieves the chronological list of records for a given patient ID.
    """
    return PATIENT_RECORDS.get(patient_id, [])

def clear_all_records():
    """Utility function to clear the in-memory database."""
    PATIENT_RECORDS.clear()