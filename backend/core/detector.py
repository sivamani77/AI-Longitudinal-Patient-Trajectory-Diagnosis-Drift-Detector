# backend/core/detector.py

from typing import List, Dict, Any

def detect_diagnosis_drift(records: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """
    Implements a basic rule to flag significant, non-linear diagnosis changes.
    Example: Prediabetes -> Normal -> Advanced Diabetic Nephropathy (Missed Progression)
    """
    flags = []
    
    # 1. Diagnosis Drift Rule: Check for the specific reversal/advancement pattern
    diagnoses = [r.get('diagnosis', '') for r in records]
    
    if (
        'Prediabetes' in diagnoses and
        'Normal' in diagnoses and 
        'Advanced Diabetic Nephropathy' in diagnoses
    ):
        flags.append({
            "type": "Diagnosis Drift",
            "message": "CRITICAL: Potential missed progression detected. Diagnosis trajectory suggests reversal (Normal) followed by severe advancement (Nephropathy). Review records immediately."
        })
        
    return flags

def detect_treatment_contradiction(records: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """
    Implements a basic rule to flag contradictions between treatment and outcome.
    Example: Aggressive Glucose Control fails to lower glucose (outcome: Hyperglycemia).
    """
    flags = []
    
    for record in records:
        treatment = record.get('treatment', '').lower()
        outcome = record.get('outcome', '').lower()
        
        # 1. Contradiction Rule: Aggressive glucose treatment without good outcome
        if 'glucose control' in treatment and 'hyperglycemia' in outcome:
             flags.append({
                "type": "Treatment Contradiction",
                "message": f"WARNING: Contradiction found in record on {record.get('date')}. Aggressive Glucose Control (Treatment) resulted in Hyperglycemia (Outcome)."
            })
             
    return flags

def analyze_trajectory(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Runs all detectors and generates the overall stability report.
    """
    if not records:
        return {
            "status": "Stable",
            "flags": [],
            "record_count": 0,
            "message": "No records to analyze."
        }
    
    # Run all detectors
    drift_flags = detect_diagnosis_drift(records)
    contradiction_flags = detect_treatment_contradiction(records)
    
    all_flags = drift_flags + contradiction_flags
    
    # Determine Status
    status = "Stable"
    if any("CRITICAL" in f['message'] for f in all_flags):
        status = "Critical"
    elif all_flags:
        status = "Warning"
        
    return {
        "status": status,
        "flags": all_flags,
        "record_count": len(records),
        "message": f"Analysis complete with {len(all_flags)} issues flagged."
    }