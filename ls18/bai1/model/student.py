from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

enrollments = relationship("Enrollment", back_populates="student")

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(50))
    status = Column(String(20))