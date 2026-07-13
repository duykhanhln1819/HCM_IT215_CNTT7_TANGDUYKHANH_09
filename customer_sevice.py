from fastapi import HTTPException
from models import CustomerModel
from schemas import CreateCustomerDTO
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

def get_all(db:Session):
    return db.query(CustomerModel).all()

def search_customer_type(db:Session, name : str):
    return db.query(CustomerModel).filter(CustomerModel.customer_type.like(f"%{name}%")).all()

def get_id(db:Session, customer_id : int):
    result = db.query(CustomerModel).filter(CustomerModel.id == customer_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="error : Not Found (Không tìm thấy khách hàng)")
    return result

def create_customer(db:Session, input : CreateCustomerDTO):
    try:
        new_customer = CustomerModel(
            full_name= input.full_name,
            email=input.email,
            phone_number=input.phone_number,
            customer_type = input.customer_type
        )
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)
        return new_customer
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500,detail="Lỗi không xác định")
    
def delete_customer(db:Session, customer_id : int):
    result = get_id(db,customer_id)
    db.delete(result)
    db.commit()
    return result


def update_customer(db:Session, team : CreateCustomerDTO, team_id : int):
    try:
        find_customer = get_id(db,team_id)
        find_customer.full_name=team.full_name
        find_customer.email=team.email
        find_customer.phone_number=team.phone_number
        find_customer.customer_type=team.customer_type
        db.commit()
        db.refresh(find_customer)
        return find_customer    
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500,detail="Lỗi không xác định")