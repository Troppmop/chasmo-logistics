""""logistics_convoys": [
        {
            "convoy_id": "CNV-2024-001",
            "origin": "DEPOT-650",
            "destination": "BASE-REIM",
            "estimated_arrival": "2024-05-10T14:00:00Z",
            "cargo_manifest_summary": "Medical supplies, Small arms ammunition",
            "escort_required": true
        },
        {
            "convoy_id": "CNV-2024-002",
            "origin": "PORT-ASH",
            "destination": "WH-NORTH-01",
            "estimated_arrival": "2024-05-12T09:30:00Z",
            "cargo_manifest_summary": "Replacement parts for Merkava IV",
            "escort_required": false
        },
        {
            "convoy_id": "CNV-2024-003",
            "origin": "WH-CENTRAL-04",
            "destination": "BASE-SAYARIM",
            "estimated_arrival": "2024-05-11T18:00:00Z",
            "cargo_manifest_summary": "Standard issue infantry gear",
            "escort_required": false
        },
        {
            "convoy_id": "CNV-2024-004",
            "origin": "WH-MED-09",
            "destination": "BASE-REIM",
            "estimated_arrival": "2024-05-10T11:00:00Z",
            "cargo_manifest_summary": "Trauma kits, Blood supply",
            "escort_required": true
        },
        {
            "convoy_id": "CNV-2024-005",
            "origin": "DEPOT-650",
            "destination": "AIR-BASE-NORTH",
            "estimated_arrival": "2024-05-13T16:00:00Z",
            "cargo_manifest_summary": "Electronic countermeasures modules",
            "escort_required": true
        }
    ]"""

from pydantic import BaseModel, Field
from typing import List

class Convoy(BaseModel):
    convoy_id: str = Field(..., description="Unique identifier for the convoy")
    origin: str = Field(..., description="Starting location of the convoy")
    destination: str = Field(..., description="Intended destination of the convoy")
    estimated_arrival: str = Field(..., description="Estimated arrival time at the destination in ISO 8601 format")
    cargo_manifest_summary: str = Field(..., description="Brief summary of the cargo being transported in the convoy")
    escort_required: bool = Field(..., description="Indicates whether an armed escort is required for the convoy")
    