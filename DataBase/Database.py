from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

dba = "sqlite:///./library_storage.db"
engine = create_engine(dba, connect_args = {"check_same_thread": False})
SessionL = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Model = declarative_base()