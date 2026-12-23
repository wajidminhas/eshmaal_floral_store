


from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker
from core.config import settings




engine = create_engine(url=settings.database_url.url, pool_pre_ping=True)
    
sessionLocal = sessionmaker(bind=engine, autoflush=False, autcommit = False)


