from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

URL = "mysql+pymysql://root:123456@localhost/course_management"

engine = create_engine(URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()