from __future__ import annotations

import os
from typing import List

from quickbooks import QuickBooks
from requests_oauthlib import OAuth2Session
from quickbooks.objects.customer import Customer as QBCustomer
from quickbooks.objects.invoice import Invoice as QBInvoice
from quickbooks.objects.estimate import Estimate as QBEstimate
from sqlalchemy.orm import Session

from models import Customer, Invoice, Estimate


class QuickBooksAgent:
    """Handle QuickBooks OAuth and CRUD sync."""

    def __init__(self) -> None:
        self.client = QuickBooks(
            sandbox=True,
            refresh_token=os.getenv("QB_REFRESH_TOKEN"),
            client_id=os.getenv("QB_CLIENT_ID"),
            client_secret=os.getenv("QB_CLIENT_SECRET"),
            company_id=os.getenv("QB_COMPANY_ID"),
        )

    def refresh_token(self) -> None:
        """Refresh OAuth access using the stored refresh token."""
        self.client.auth_client.refresh(refresh_token=self.client.refresh_token)
        self.client.session = OAuth2Session(
            self.client.auth_client.client_id,
            token={
                "access_token": self.client.auth_client.access_token,
                "refresh_token": self.client.auth_client.refresh_token,
                "token_type": "bearer",
            },
        )
        self.client.refresh_token = self.client.auth_client.refresh_token

    def fetch_customers(self) -> List[QBCustomer]:
        try:
            return QBCustomer.all(qb=self.client)
        except Exception:
            return []

    def fetch_invoices(self) -> List[QBInvoice]:
        try:
            return QBInvoice.all(qb=self.client)
        except Exception:
            return []

    def fetch_estimates(self) -> List[QBEstimate]:
        try:
            return QBEstimate.all(qb=self.client)
        except Exception:
            return []

    def sync_customers(self, db: Session) -> List[Customer]:
        results: List[Customer] = []
        for qc in self.fetch_customers():
            customer = db.query(Customer).filter_by(qb_id=qc.Id).first()
            if not customer:
                bill = getattr(qc, "BillAddr", None)
                ship = getattr(qc, "ShipAddr", None)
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
                bill = getattr(qc, "BillAddr", None)
                ship = getattr(qc, "ShipAddr", None)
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

    def sync_invoices(self, db: Session) -> List[Invoice]:
        results: List[Invoice] = []
        for qi in self.fetch_invoices():
            invoice = db.query(Invoice).filter_by(qb_id=qi.Id).first()
            record = qi.to_dict() if hasattr(qi, "to_dict") else {}
            if not invoice:
                invoice = Invoice(
                    qb_id=qi.Id,
                    amount=qi.TotalAmt,
                    doc_number=getattr(qi, "DocNumber", None),
                    due_date=getattr(qi, "DueDate", None),
                    customer_name=getattr(qi, "CustomerRef", {}).get("name"),
                    data=record,
                )
                db.add(invoice)
            else:
                invoice.amount = qi.TotalAmt
                invoice.doc_number = getattr(qi, "DocNumber", None)
                invoice.due_date = getattr(qi, "DueDate", None)
                invoice.customer_name = getattr(qi, "CustomerRef", {}).get("name")
                invoice.data = record
            results.append(invoice)
        db.commit()
        return results

    def sync_estimates(self, db: Session) -> List[Estimate]:
        results: List[Estimate] = []
        for qe in self.fetch_estimates():
            est = db.query(Estimate).filter_by(qb_id=qe.Id).first()
            record = qe.to_dict() if hasattr(qe, "to_dict") else {}
            if not est:
                est = Estimate(
                    qb_id=qe.Id,
                    amount=qe.TotalAmt,
                    doc_number=getattr(qe, "DocNumber", None),
                    due_date=getattr(qe, "DueDate", None),
                    customer_name=getattr(qe, "CustomerRef", {}).get("name"),
                    data=record,
                )
                db.add(est)
            else:
                est.amount = qe.TotalAmt
                est.doc_number = getattr(qe, "DocNumber", None)
                est.due_date = getattr(qe, "DueDate", None)
                est.customer_name = getattr(qe, "CustomerRef", {}).get("name")
                est.data = record
            results.append(est)
        db.commit()
        return results

    def sync_all(self, db: Session) -> None:
        self.sync_customers(db)
        self.sync_invoices(db)
        self.sync_estimates(db)

    def handle_webhook(self, payload: dict, db: Session) -> None:
        # Placeholder for webhook processing
        self.sync_all(db)

    def exchange_code(self, code: str) -> None:
        # Placeholder for OAuth code exchange
        pass
