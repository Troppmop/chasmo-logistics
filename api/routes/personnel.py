from shared.schemas.personnel import Personnel
from fastapi import APIRouter, Request, HTTPException
router = APIRouter()

@router.post("/personnel")
async def add_personnel(personnel: Personnel, request: Request):
    # 1. Access persistent connections from app.state
    pg_conn = request.app.state.postgres
    kafka_producer = request.app.state.kafka

    try:
        # 2. Write to PostgreSQL (Primary Record)
        # Assuming your PostgresConnection has a method like 'insert_personnel'
        
        
        

        # 3. Produce to Kafka (Triggers downstream Cleaner/Indexer)
        # Using the Pydantic model's .json() or .dict() for the message value
        request.app.state.kafka.produce(
            topic="personnel_ingest", 
            value=personnel.json()
        )
        request.app.state.kafka.producer.flush()

        return {"status": "success", "data": personnel}

    except Exception as e:
        # In a mission-critical system, log the error for the S-2/S-4 officers
        print(f"Failed to ingest personnel: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")