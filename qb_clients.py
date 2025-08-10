import os
from typing import List
from quickbooks import QuickBooks
from quickbooks.objects.customer import Customer as QBCustomer
from quickbooks.objects.invoice import Invoice as QBInvoice
from quickbooks.objects.estimate import Estimate as QBEstimate
from sqlalchemy.orm import Session
from models import Customer, Invoice, Estimate


def get_client() -> QuickBooks:
    """Create QuickBooks client using env vars."""
    return QuickBooks(
        sandbox=True,
        refresh_token=os.getenv("QB_REFRESH_TOKEN"),
        client_id=os.getenv("QB_CLIENT_ID"),
        client_secret=os.getenv("QB_CLIENT_SECRET"),
        company_id=os.getenv("QB_COMPANY_ID"),
    )


def sync_customers(db: Session) -> List[Customer]:
    """Fetch customers from QuickBooks and store/update DB."""
    qb = get_client()
    try:
        qb_customers = QBCustomer.all(qb=qb)
    except Exception:
        qb_customers = []
    results = []
    for qc in qb_customers:
        customer = db.query(Customer).filter_by(qb_id=qc.Id).first()
        bill = getattr(qc, "BillAddr", None)
        ship = getattr(qc, "ShipAddr", None)
        if not customer:
            customer = Customer(
                qb_id=qc.Id,
                full_name=qc.DisplayName,
                phone=getattr(qc, "PrimaryPhone", {}).get("FreeFormNumber"),
                mobile=getattr(qc, "Mobile", {}).get("FreeFormNumber"),
                email=getattr(qc, "PrimaryEmailAddr", {}).get("Address"),
                billing_address=getattr(bill, "Line1", None),
                billing_city=getattr(bill, "City", None),
                billing_state=getattr(bill, "CountrySubDivisionCode", None),
                billing_zip=getattr(bill, "PostalCode", None),
                billing_country=getattr(bill, "Country", None),
                shipping_address=getattr(ship, "Line1", None),
                shipping_city=getattr(ship, "City", None),
                shipping_state=getattr(ship, "CountrySubDivisionCode", None),
                shipping_zip=getattr(ship, "PostalCode", None),
                shipping_country=getattr(ship, "Country", None),
            )
            db.add(customer)
        else:
            customer.full_name = qc.DisplayName
            customer.phone = getattr(qc, "PrimaryPhone", {}).get("FreeFormNumber")
            customer.mobile = getattr(qc, "Mobile", {}).get("FreeFormNumber")
            customer.email = getattr(qc, "PrimaryEmailAddr", {}).get("Address")
            customer.billing_address = getattr(bill, "Line1", None)
            customer.billing_city = getattr(bill, "City", None)
            customer.billing_state = getattr(bill, "CountrySubDivisionCode", None)
            customer.billing_zip = getattr(bill, "PostalCode", None)
            customer.billing_country = getattr(bill, "Country", None)
            customer.shipping_address = getattr(ship, "Line1", None)
            customer.shipping_city = getattr(ship, "City", None)
            customer.shipping_state = getattr(ship, "CountrySubDivisionCode", None)
            customer.shipping_zip = getattr(ship, "PostalCode", None)
            customer.shipping_country = getattr(ship, "Country", None)
        results.append(customer)
    db.commit()
    return results


def sync_invoices(db: Session) -> List[Invoice]:
    qb = get_client()
    try:
        qb_invoices = QBInvoice.all(qb=qb)
    except Exception:
        qb_invoices = []
    results = []
    for qi in qb_invoices:
        inv = db.query(Invoice).filter_by(qb_id=qi.Id).first()
        amt = getattr(qi, "TotalAmt", 0)
        record = qi.to_dict() if hasattr(qi, "to_dict") else {}
        if not inv:
            inv = Invoice(
                qb_id=qi.Id,
                amount=amt,
                doc_number=getattr(qi, "DocNumber", None),
                due_date=getattr(qi, "DueDate", None),
                customer_name=getattr(qi, "CustomerRef", {}).get("name"),
                data=record,
            )
            db.add(inv)
        else:
            inv.amount = amt
            inv.doc_number = getattr(qi, "DocNumber", None)
            inv.due_date = getattr(qi, "DueDate", None)
            inv.customer_name = getattr(qi, "CustomerRef", {}).get("name")
            inv.data = record
        results.append(inv)
    db.commit()
    return results


def sync_estimates(db: Session) -> List[Estimate]:
    qb = get_client()
    try:
        qb_ests = QBEstimate.all(qb=qb)
    except Exception:
        qb_ests = []
    results = []
    for qe in qb_ests:
        est = db.query(Estimate).filter_by(qb_id=qe.Id).first()
        amt = getattr(qe, "TotalAmt", 0)
        record = qe.to_dict() if hasattr(qe, "to_dict") else {}
        if not est:
            est = Estimate(
                qb_id=qe.Id,
                amount=amt,
                doc_number=getattr(qe, "DocNumber", None),
                due_date=getattr(qe, "DueDate", None),
                customer_name=getattr(qe, "CustomerRef", {}).get("name"),
                data=record,
            )
            db.add(est)
        else:
            est.amount = amt
            est.doc_number = getattr(qe, "DocNumber", None)
            est.due_date = getattr(qe, "DueDate", None)
            est.customer_name = getattr(qe, "CustomerRef", {}).get("name")
            est.data = record
        results.append(est)
    db.commit()
    return results


def sync_all(db: Session):
    sync_customers(db)
    sync_invoices(db)
    sync_estimates(db)
