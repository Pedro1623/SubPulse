from fastapi import FastAPI, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

import database
import models
import schemas

app = FastAPI(title="SubPulse API", version="1.0.0")

# Cria as tabelas no banco de dados SQLite automaticamente
models.Base.metadata.create_all(bind=database.engine)

# Pega todos os dados da variável "app"
@app.post("/subscriptions/", response_model=schemas.SubscriptionResponse)

# Cria a função de criação da assinatura
def create_subscription(subscription: schemas.SubscriptionCreate, db: Session = Depends(database.get_db)):
    db_subscription = models.SubscriptionModel(**subscription.dict())
    db.add(db_subscription)
    db.commit()
    db.refresh(db_subscription)
    return db_subscription

@app.get("/subscriptions/", response_model=List[schemas.SubscriptionResponse])

#Lista as assinaturas
def get_subscriptions(db: Session = Depends(database.get_db)):
    subscriptions = db.query(models.SubscriptionModel).all()
    return subscriptions

@app.get("/")
def root():
    return RedirectResponse(url="/docs")

@app.get("/subscrition/summary", response_model=schemas.SubscritionSummary)

def get_summary(db: Session = Depends(database.get_db)):

    # Busca todas as assinaturas ativas
    active_subs = db.query(models.SubscriptionModel).filter(models.SubscriptionModel.is_active == True).all()

    total_active = len(active_subs)
    monthly_total = 0.0
    yearly_total = 0.0

    # Percorre as assinaturas ativas para calcular os valores
    for sub in active_subs:
        if sub.billing_cycle.lower() in ["monthly", "mensal"]:
            monthly_total += sub.price
            yearly_total += sub.price * 12

        elif sub.billing_cycle.lower() in ["yearly", "anual"]:
            yearly_total += sub.price
            monthly_total += sub.price / 12

    return total_active, monthly_total, yearly_total 


@app.get("/subscriptions/{subscription_id}", response_model=schemas.SubscriptionResponse)

# Procura a assinatura que deseja
def get_subscription(subscription_id: int, db: Session = Depends(database.get_db)):
    subscription = db.query(models.SubscriptionModel).filter(models.SubscriptionModel.id == subscription_id).first()

    # Se não existir a assinatura que procuro, manda uma mensagem ao invés de quebrar o código
    if not subscription:
        raise HTTPException(status_code=404, detail="Subscription not found")
        
    return subscription

@app.delete("/subscriptions/{subscription_id}", status_code=204)

# Deleta a assinatura
def delete_subscription(subscription_id: int, db: Session = Depends(database.get_db)):
    subscription = db.query(models.SubscriptionModel).filter(models.SubscriptionModel.id == subscription_id).first()
    
    if not subscription:
        raise HTTPException(status_code=404, detail="Subscription not found")
        
    db.delete(subscription)
    db.commit()
    return None

@app.put("/subscriptions/{subscription_id}", response_model=schemas.SubscriptionResponse)

# Atualiza a assinatura desejada
def update_subscription(subscription_id: int, subscription: schemas.SubscriptionCreate, db: Session = Depends(database.get_db)):
    db_subscription = db.query(models.SubscriptionModel).filter(models.SubscriptionModel.id == subscription_id).first()
    
    if not db_subscription:
        raise HTTPException(status_code=404, detail="Subscription not found")
        
    for key, value in subscription.dict().items():
        setattr(db_subscription, key, value)
        
    db.commit()
    db.refresh(db_subscription)
    return db_subscription