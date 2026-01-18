from urllib.parse import urlparse, parse_qs, urlencode
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings


def get_async_database_url() -> str:
    url = settings.DATABASE_URL
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+asyncpg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+asyncpg://", 1)
    
    if "sslmode=" in url:
        parsed = urlparse(url)
        params = parse_qs(parsed.query)
        sslmode = params.pop("sslmode", [None])[0]
        new_query = urlencode(params, doseq=True)
        url = parsed._replace(query=new_query).geturl()
    
    return url


def get_connect_args():
    url = settings.DATABASE_URL
    if "sslmode=require" in url or "sslmode=prefer" in url:
        return {"ssl": "require"}
    return {}


engine = create_async_engine(
    get_async_database_url(), 
    echo=False,
    connect_args=get_connect_args()
)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
