from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Payment History API")

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]
orders_dict = {order["id"]: order for order in orders_list}

@app.get("/orders/{order_id}/payment", tags=["Payment"])
def get_payment_history(order_id: int):
    try:
        order = orders_dict.get(order_id)
        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại"
            )
        return {
            "message": "Lấy lịch sử thanh toán thành công",
            "data": {
                "order_id": order["id"],
                "code": order["code"],
                "payment_status": order["payment_status"],
                "method": order["method"]
            }
        }
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống đang gặp sự cố, vui lòng thử lại sau"
        )

@app.get("/orders/{order_id}/payment-demo-crash", tags=["Payment"])
def get_payment_history_demo_crash(order_id: int):
    try:
        order = orders_dict.get(order_id)
        if order is None:
            raise HTTPException(status_code=404, detail="Đơn hàng không tồn tại")
        broken_result = order["code"] + 12345
        return {"data": broken_result}
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống đang gặp sự cố, vui lòng thử lại sau"
        )