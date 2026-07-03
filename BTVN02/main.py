'''
1. Chỉ ra lỗi bằng test case cụ thể 
    test case 1:
        Dữ liệu/Endpoint gửi lên: PUT /orders/999/status với status="SHIPPING"
        Kết quả hiện tại: code: 200, {"statusCode": 200, "message": "Cập nhật thành công", "data": null}
        Kết quả đúng mong muốn: code: 404, Not Found
        Lỗi phát hiện: do dùng print() không có câu lệnh kết thúc khi không tìm thấy nên code sẽ chạy xuống dưới

    test case 1:
        Dữ liệu/Endpoint gửi lên: PUT /orders/1/status với status="TRONG_SANG"
        Kết quả hiện tại: code: 200, {"error": "Trạng thái không hợp lệ"}
        Kết quả đúng mong muốn: code: 400, {"error": "Trạng thái không hợp lệ"}
        Lỗi phát hiện: status không hợp lệ vẫn trả code 200_ok
'''

# 2. Sửa code
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        raise HTTPException(status_code=404, detail="Not found")
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        raise HTTPException (status_code=400, detail="error: Trạng thái không hợp lệ") 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}
