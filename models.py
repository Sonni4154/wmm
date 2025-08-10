from sqlalchemy import Column, Integer, String, Numeric, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True)
    qb_id = Column(Integer, unique=True, index=True, nullable=True)
    full_name = Column(String)
    phone = Column(String, nullable=True)
    mobile = Column(String, nullable=True)
    email = Column(String, nullable=True)
    billing_address = Column(String, nullable=True)
    billing_city = Column(String, nullable=True)
    billing_state = Column(String, nullable=True)
    billing_zip = Column(String, nullable=True)
    billing_country = Column(String, nullable=True)
    shipping_address = Column(String, nullable=True)
    shipping_city = Column(String, nullable=True)
    shipping_state = Column(String, nullable=True)
    shipping_zip = Column(String, nullable=True)
    shipping_country = Column(String, nullable=True)
    resale_number = Column(String, nullable=True)

class Estimate(Base):
    __tablename__ = "estimates"
    id = Column(Integer, primary_key=True)
    qb_id = Column(Integer, unique=True, index=True, nullable=True)
    amount = Column(Numeric)
    doc_number = Column(String, nullable=True)
    due_date = Column(String, nullable=True)
    customer_name = Column(String, nullable=True)
    data = Column(JSON, nullable=True)

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True)
    qb_id = Column(Integer, unique=True, index=True, nullable=True)
    amount = Column(Numeric)
    doc_number = Column(String, nullable=True)
    due_date = Column(String, nullable=True)
    customer_name = Column(String, nullable=True)
    data = Column(JSON, nullable=True)


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    qb_id = Column(Integer, unique=True, index=True, nullable=True)
    product = Column(String)
    type = Column(String, nullable=True)
    description = Column(String, nullable=True)
    price = Column(Numeric, nullable=True)
