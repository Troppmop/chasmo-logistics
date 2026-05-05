""""personnel": [
        {
            "id": "IDF-P-829104",
            "rank": "Rav-Seren",
            "specialization": "Logistics Officer",
            "unit": "98th Paratroopers Division",
            "clearance_level": "Secret",
            "current_status": "Active Duty"
        },
        {
            "id": "IDF-P-774211",
            "rank": "Samal Rishon",
            "specialization": "Heavy Equipment Operator",
            "unit": "Logistics Corps - Southern Command",
            "clearance_level": "Confidential",
            "current_status": "Reserve"
        },
        {
            "id": "IDF-P-901233",
            "rank": "Aluf Mishne",
            "specialization": "Supply Chain Management",
            "unit": "General Staff - J4",
            "clearance_level": "Top Secret",
            "current_status": "Active Duty"
        },
        {
            "id": "IDF-P-552190",
            "rank": "Seren",
            "specialization": "Ordnance Specialist",
            "unit": "Givati Brigade",
            "clearance_level": "Secret",
            "current_status": "Active Duty"
        },
        {
            "id": "IDF-P-110284",
            "rank": "Rav-Sarnat",
            "specialization": "Medical Logistics",
            "unit": "Medical Corps",
            "clearance_level": "Secret",
            "current_status": "Active Duty"
        }
    ]"""
from pydantic import BaseModel, Field
from typing import List

class Personnel(BaseModel):
    id: str = Field(..., description="Unique identifier for the personnel")
    rank: str = Field(..., description="Military rank of the personnel")
    specialization: str = Field(..., description="Area of expertise or role within the military")
    unit: str = Field(..., description="Military unit or division the personnel belongs to")
    clearance_level: str = Field(..., description="Security clearance level of the personnel")
    current_status: str = Field(..., description="Current duty status of the personnel")
