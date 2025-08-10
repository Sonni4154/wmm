from fastapi import APIRouter
import asyncpg

router = APIRouter()

@router.get("/status/db")
async def db_check():
    try:
        conn = await asyncpg.connect(
            user="sonny",
            password="trustno2$",
            database="sync",
            host="23.128.116.14",
            port=5432
        )
        version = await conn.fetchval("SELECT version();")
        await conn.close()
        return {"status": "Connected ✅", "version": version}
    except Exception as e:
        return {"status": "Failed ❌", "error": str(e)}
