
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Order Management API")

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}", tags=["orders"])
def get_orders_by_status(status: str):
    # 1. Định nghĩa danh sách các trạng thái hợp lệ
    valid_statuses = ["pending", "paid", "cancelled"]
    
    # 2. Kiểm tra tính hợp lệ của status người dùng truyền vào
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail="Trạng thái đơn hàng không hợp lệ")
        
    # 3. Tiến hành lọc dữ liệu (Áp dụng logic mảng đã học ở Bài 2)
    result = []
    for order in orders:
        if order["status"] == status:
            result.append(order)
            
    return result