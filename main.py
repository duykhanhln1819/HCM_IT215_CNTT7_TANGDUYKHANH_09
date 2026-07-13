from fastapi import FastAPI,HTTPException,status, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from models import CustomerModel
from schemas import CreateCustomerDTO
import customer_sevice
app = FastAPI(
    title="Manager Customer"
)

Base.metadata.create_all(bind = engine)

@app.get("/",status_code= status.HTTP_200_OK)
def test(db:Session = Depends(get_db)):
    return {
        "message" : "API đang chạy",
        "data" : None
    }

@app.get("/customer",status_code= status.HTTP_200_OK)
def get_all_customer(db:Session = Depends(get_db)):
    customer = customer_sevice.get_all(db)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Lấy danh sách khách hàng thành công",
        "data" : customer
    }

@app.get("/customer/name",status_code= status.HTTP_200_OK)
def search_customer_type_main(name: str , db:Session = Depends(get_db)):
    customer = customer_sevice.search_customer_type(db, name)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Tìm kiếm khách hàng thành công",
        "data" : customer
    }

@app.get("/customer/{customter_id}",status_code= status.HTTP_200_OK)
def get_customer_id(customter_id: int , db:Session = Depends(get_db)):
    customer = customer_sevice.get_id(db, customter_id)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Lấy danh sách khách hàng thành công",
        "data" : customer
    }

@app.post("/customer",status_code= status.HTTP_200_OK)
def create_customer_main(input : CreateCustomerDTO,db:Session = Depends(get_db)):
    customer = customer_sevice.create_customer(db, input)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Tạo khách hàng mới thành công",
        "data" : customer
    }

@app.put("/customer/{customer_id}",status_code= status.HTTP_200_OK)
def update_customer_main(team_id : int,team : CreateCustomerDTO ,db:Session = Depends(get_db)):
    customer = customer_sevice.update_customer(db, team,team_id)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Cập nhật khách hàng thành công",
        "data" : customer
    }

@app.delete("/customer/{customter_id}",status_code= status.HTTP_200_OK)
def delete_customer_main(customter_id: int , db:Session = Depends(get_db)):
    customer = customer_sevice.delete_customer(db, customter_id)
    return {
        "statusCode" : 200,
        "error" : None,
        "message" : "Xóa khách hàng thành công",
        "data" : customer
    }