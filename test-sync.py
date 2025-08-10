import asyncio
import asyncpg

async def test_invoice_estimate_sync():
    DB_USER = "sonny"
    DB_PASSWORD = "trustno2$"
    DB_NAME = "sync"
    DB_VPS = "23.128.116.14"
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_VPS}:5432/{DB_NAME}"

    try:
        conn = await asyncpg.connect(DATABASE_URL)
        invoices = await conn.fetch("SELECT * FROM invoices LIMIT 5")
        estimates = await conn.fetch("SELECT * FROM estimates LIMIT 5")
        await conn.close()

        print("✅ Invoices:")
        for row in invoices:
            print(dict(row))

        print("\n✅ Estimates:")
        for row in estimates:
            print(dict(row))

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_invoice_estimate_sync())
