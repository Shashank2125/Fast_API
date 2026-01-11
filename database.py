from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .env import db_url
#username : pasword@localhost/database name

engine=create_engine(db_url)

session=sessionmaker(autocommit=False,autoflush=False,bind=engine)