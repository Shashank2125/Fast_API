from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
#username : pasword@localhost/database name
db_url="postgresql://postgres:8957@localhost:5432/Project"
engine=create_engine(db_url)

session=sessionmaker(autocommit=False,autoflush=False,bind=engine)