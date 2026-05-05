""""weapons_systems": [
        {
            "system_id": "WS-MRKV-4",
            "nomenclature": "Merkava Mark 4M",
            "category": "Main Battle Tank",
            "status": "Operational",
            "last_maintenance_date": "2024-03-12",
            "assigned_unit": "401st Armored Brigade"
        },
        {
            "system_id": "WS-IRON-D",
            "nomenclature": "Iron Dome Interceptor Battery",
            "category": "Air Defense",
            "status": "Deployment Ready",
            "last_maintenance_date": "2024-04-01",
            "assigned_unit": "Air Defense Command"
        },
        {
            "system_id": "WS-SPY-NLOS",
            "nomenclature": "Spike NLOS",
            "category": "Anti-Tank Guided Missile",
            "status": "In Stock",
            "last_maintenance_date": "2024-01-15",
            "assigned_unit": "Logistics Depot 650"
        },
        {
            "system_id": "WS-NAMER-APC",
            "nomenclature": "Namer IFV",
            "category": "Infantry Fighting Vehicle",
            "status": "Maintenance",
            "last_maintenance_date": "2024-04-20",
            "assigned_unit": "Golani Brigade"
        },
        {
            "system_id": "WS-ATM-2000",
            "nomenclature": "ATMOS 2000",
            "category": "Self-Propelled Artillery",
            "status": "Operational",
            "last_maintenance_date": "2024-02-28",
            "assigned_unit": "215th Artillery Brigade"
        }
    ]"""

from pydantic import BaseModel, Field
from typing import List

class Weapon(BaseModel):
    system_id: str = Field(..., description="Unique identifier for the weapon system")
    nomenclature: str = Field(..., description="Official name or designation of the weapon system")
    category: str = Field(..., description="Classification of the weapon system")
    status: str = Field(..., description="Current operational status of the weapon system")
    last_maintenance_date: str = Field(..., description="Date of the last maintenance performed on the weapon system")
    assigned_unit: str = Field(..., description="Military unit to which the weapon system is assigned")