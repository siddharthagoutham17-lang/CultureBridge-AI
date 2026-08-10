from pydantic import BaseModel

class CultureRequest(BaseModel):
    text: str
    country: str
    relationship: str
    communication_type: str
    formality: str