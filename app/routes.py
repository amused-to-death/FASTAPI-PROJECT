from fastapi import APIRouter
from pydantic import BaseModel
from app.config.database import get_connection

router = APIRouter()

# Pydantic model for request body
class LeadCreate(BaseModel):
    company_name: str
    requirement_type: str
    status: str = "Pending"  # default if not provided

# POST endpoint to create a lead
@router.post("/leads")
def create_lead(lead: LeadCreate):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO leads (company_name, requirement_type, status)
            VALUES (%s, %s, %s)
            RETURNING lead_id;
        """, (lead.company_name, lead.requirement_type, lead.status))

        new_id = cur.fetchone()['lead_id']
        conn.commit()
        cur.close()
        conn.close()

        return {"message": "Lead created successfully", "lead_id": new_id}

    except Exception as e:
        return {"error": str(e)}
