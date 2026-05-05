"""
"locations": [
        {
            "loc_id": "BASE-TEL-NOF",
            "name": "Tel Nof Airbase",
            "type": "Air Force Base",
            "coordinates": {
                "lat": 31.839,
                "lng": 34.818
            },
            "capacity_level": "High",
            "security_protocol": "Level 5"
        },
        {
            "loc_id": "DEPOT-650",
            "name": "Tel HaShomer Logistics Center",
            "type": "Supply Depot",
            "coordinates": {
                "lat": 32.043,
                "lng": 34.846
            },
            "capacity_level": "Maximum",
            "security_protocol": "Level 4"
        },
        {
            "loc_id": "BASE-REIM",
            "name": "Camp Re'im",
            "type": "Division Headquarters",
            "coordinates": {
                "lat": 31.385,
                "lng": 34.46
            },
            "capacity_level": "Medium",
            "security_protocol": "Level 4"
        },
        {
            "loc_id": "PORT-ASH",
            "name": "Ashdod Port Terminal",
            "type": "Sea Port / Logistics Node",
            "coordinates": {
                "lat": 31.85,
                "lng": 34.65
            },
            "capacity_level": "High",
            "security_protocol": "Level 3"
        },
        {
            "loc_id": "BASE-SAYARIM",
            "name": "Sayarim Training Base",
            "type": "Training Facility",
            "coordinates": {
                "lat": 29.98,
                "lng": 34.82
            },
            "capacity_level": "Medium",
            "security_protocol": "Level 3"
        }
    ]"""

from pydantic import BaseModel, Field
from typing import List

class Location(BaseModel):
    loc_id: str = Field(..., description="Unique identifier for the location")
    name: str = Field(..., description="Name of the location")
    type: str = Field(..., description="Type or category of the location")
    coordinates: dict = Field(..., description="Geographical coordinates (latitude and longitude) of the location")
    capacity_level: str = Field(..., description="Current capacity level of the location")
    security_protocol: str = Field(..., description="Security protocol level in place at the location")