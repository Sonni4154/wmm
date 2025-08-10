# routers/sync.py

from fastapi import APIRouter
from app.agents.quickbooks_agent import QuickBooksAgent
import logging

router = APIRouter()

@router.get("/status/sync")
async def sync_now():
    try:
        agent = QuickBooksAgent()
        await agent.sync_invoices_and_estimates()
        logging.info("✅ Manual sync completed successfully")
        return {"status": "Success ✅"}
    except Exception as e:
        logging.error(f"❌ Manual sync failed: {e}")
        return {"status": "Failed ❌", "error": str(e)}
