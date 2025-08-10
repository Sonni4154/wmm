-- schema.sql
CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    qb_id INTEGER UNIQUE,
    full_name TEXT NOT NULL,
    phone TEXT,
    mobile TEXT,
    email TEXT,
    billing_address TEXT,
    billing_city TEXT,
    billing_state TEXT,
    billing_zip TEXT,
    billing_country TEXT,
    shipping_address TEXT,
    shipping_city TEXT,
    shipping_state TEXT,
    shipping_zip TEXT,
    shipping_country TEXT,
    resale_number TEXT
);
CREATE TABLE IF NOT EXISTS estimates (
    id SERIAL PRIMARY KEY,
    qb_id INTEGER UNIQUE,
    amount NUMERIC NOT NULL,
    doc_number TEXT,
    due_date TEXT,
    customer_name TEXT,
    data JSON
);
CREATE TABLE IF NOT EXISTS invoices (
    id SERIAL PRIMARY KEY,
    qb_id INTEGER UNIQUE,
    amount NUMERIC NOT NULL,
    doc_number TEXT,
    due_date TEXT,
    customer_name TEXT,
    data JSON
);

CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    qb_id INTEGER UNIQUE,
    product TEXT NOT NULL,
    type TEXT,
    description TEXT,
    price NUMERIC
);
