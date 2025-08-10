from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Customer, Estimate, Invoice
from app.agents.quickbooks_agent import QuickBooksAgent

agent = QuickBooksAgent()

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/customers")
def list_customers(db: Session = Depends(get_db)):
    customers = db.query(Customer).all()
    return [
        {
            "id": c.id,
            "qb_id": c.qb_id,
            "full_name": c.full_name,
            "phone": c.phone,
            "mobile": c.mobile,
            "email": c.email,
        }
        for c in customers
    ]


@router.get("/invoices")
def list_invoices(db: Session = Depends(get_db)):
    invoices = db.query(Invoice).all()
    return [
        {
            "id": i.id,
            "qb_id": i.qb_id,
            "amount": float(i.amount),
            "doc_number": i.doc_number,
            "due_date": i.due_date,
            "customer_name": i.customer_name,
        }
        for i in invoices
    ]


@router.get("/estimates")
def list_estimates(db: Session = Depends(get_db)):
    estimates = db.query(Estimate).all()
    return [
        {
            "id": e.id,
            "qb_id": e.qb_id,
            "amount": float(e.amount),
            "doc_number": e.doc_number,
            "due_date": e.due_date,
            "customer_name": e.customer_name,
        }
        for e in estimates
    ]


@router.post("/sync")
def manual_sync(db: Session = Depends(get_db)):
    agent.sync_all(db)
    return {"status": "synced"}


@router.post("/webhook")
async def webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.json()
    agent.handle_webhook(payload, db)
    return {"status": "ok"}


@router.get("/oauth/callback")
def oauth_callback(code: str):
    agent.exchange_code(code)
    return {"status": "authorized"}

#router = APIRouter()
#invoice_agent = QuickBooksInvoiceAgent()

@router.get("/status/invoice-sync")
async def invoice_sync_status():
    return invoice_agent.get_status()
