from pydantic import BaseModel, Field

class QuoteItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)
    
class QuoteRequest(BaseModel):
    items: list[QuoteItem]