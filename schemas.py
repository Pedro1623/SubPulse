from pydantic import BaseModel
from typing import Optional

# Criando a classe de inscrição
class SubscriptionBase(BaseModel):
    name: str
    price: float
    billing_cycle: str
    renewal_day: int
    category: str
    is_active: Optional[bool] = True

class SubscriptionCreate(SubscriptionBase):
    pass

class SubscriptionResponse(SubscriptionBase):
    id: int

    class Config:
        from_attributes = True

class SubscritionSummary(BaseModel):
    total_active: int
    monthly_total: int
    yearly_total: int