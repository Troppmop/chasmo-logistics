"""
"targets_operational": [
        {
            "target_id": "TGT-BKR-001",
            "type": "Hardened Bunker",
            "priority": "High",
            "coordinates": {
                "lat": 31.501,
                "lng": 34.456
            },
            "intel_confidence": 0.85,
            "status": "Identified"
        },
        {
            "target_id": "TGT-COM-042",
            "type": "Communication Hub",
            "priority": "Medium",
            "coordinates": {
                "lat": 32.794,
                "lng": 35.531
            },
            "intel_confidence": 0.92,
            "status": "Surveillance"
        },
        {
            "target_id": "TGT-LAUNCH-09",
            "type": "Mobile Rocket Launcher",
            "priority": "Critical",
            "coordinates": {
                "lat": 31.252,
                "lng": 34.281
            },
            "intel_confidence": 0.7,
            "status": "Active"
        },
        {
            "target_id": "TGT-DEPOT-12",
            "type": "Ammunition Storage",
            "priority": "High",
            "coordinates": {
                "lat": 33.27,
                "lng": 35.21
            },
            "intel_confidence": 0.78,
            "status": "Identified"
        },
        {
            "target_id": "TGT-TUN-88",
            "type": "Subterranean Infrastructure",
            "priority": "High",
            "coordinates": {
                "lat": 31.442,
                "lng": 34.331
            },
            "intel_confidence": 0.65,
            "status": "Validated"
        }
    ]"""

from pydantic import BaseModel, Field
from typing import List

class Target(BaseModel):
    target_id: str = Field(..., description="Unique identifier for the target")
    type: str = Field(..., description="Classification of the target")
    priority: str = Field(..., description="Priority level for engaging the target")
    coordinates: dict = Field(..., description="Geographical coordinates of the target")
    intel_confidence: float = Field(..., description="Confidence level of the intelligence regarding the target")
    status: str = Field(..., description="Current status of the target (e.g., Identified, Surveillance, Active)")