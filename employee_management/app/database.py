from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlarchemy.orm import sessionmaker

DATABASE_URL ="postgresql://postgres:Hr_manager@db.ayaqnzbmbsudasysmaij.supabase.co:5432/postgres"
engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session