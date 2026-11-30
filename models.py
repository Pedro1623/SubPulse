from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

# Criando a base de assinatura, como: id, nome do assinante, preço, ciclo de pagamento, dia de vencimento, categoria e se a assinatura está ativa
class SubscriptionModel(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    billing_cycle = Column(String)
    renewal_day = Column(Integer)
    category = Column(String)
    is_active = Column(Boolean, default=True)