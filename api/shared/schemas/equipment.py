""""equipment_inventory": [
        {
            "item_id": "EQ-NVG-PVS14",
            "description": "Night Vision Goggles PVS-14",
            "quantity": 450,
            "location_id": "WH-NORTH-01",
            "condition": "New",
            "reorder_point": 50
        },
        {
            "item_id": "EQ-BR-VEST-L3",
            "description": "Ceramic Body Armor Level III",
            "quantity": 1200,
            "location_id": "WH-CENTRAL-04",
            "condition": "Serviceable",
            "reorder_point": 200
        },
        {
            "item_id": "EQ-COM-PRC152",
            "description": "Handheld Tactical Radio",
            "quantity": 320,
            "location_id": "WH-SOUTH-02",
            "condition": "Serviceable",
            "reorder_point": 30
        },
        {
            "item_id": "EQ-MED-IFAK",
            "description": "Improved First Aid Kit",
            "quantity": 5000,
            "location_id": "WH-MED-09",
            "condition": "New",
            "reorder_point": 1000
        },
        {
            "item_id": "EQ-GEN-10KW",
            "description": "Mobile Diesel Generator 10KW",
            "quantity": 15,
            "location_id": "WH-NORTH-01",
            "condition": "Repair Required",
            "reorder_point": 5
        }
    ]"""

from pydantic import BaseModel, Field
from typing import List

class Equipment(BaseModel):
    item_id: str = Field(..., description="Unique identifier for the equipment item")
    description: str = Field(..., description="Detailed description of the equipment item")
    quantity: int = Field(..., description="Current quantity of the equipment item in inventory")
    location_id: str = Field(..., description="Identifier for the storage location of the equipment item")
    condition: str = Field(..., description="Current condition status of the equipment item")
    reorder_point: int = Field(..., description="Inventory level at which the equipment item should be reordered")