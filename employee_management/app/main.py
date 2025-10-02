from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
app = FastAPI()
@app.get("/")
async def root( db: AsyncSession = Depends(get_db)):
    results = await db.execute("select now()")
    time_now = results.scalar()
    return {"message": "hello supabase", "time ": time_now }

