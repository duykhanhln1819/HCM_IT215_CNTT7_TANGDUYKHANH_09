from sqlalchemy import Column, Integer,String
from database import Base

class CustomerModel(Base):
    __tablename__ = "customers"

    id = Column(Integer,primary_key=True,autoincrement=True)
    full_name = Column(String(100),nullable=False)
    email = Column(String(100),nullable=False, unique=True)
    phone_number = Column(String(20),nullable=False,unique=True)
    customer_type = Column(String(50),nullable=False)