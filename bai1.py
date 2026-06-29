from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
"""
Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
-> lý do là vì fastapi chỉ trả về đúng đường dẫn mà nó khai báo 

Dòng code nào đang khai báo sai Path Parameter?
-> @app.get("/products/product_id") dòng này bị sai 
khi khai báo path paramenter thì phải ở trong {}  sửa lại "/products/{product_id}"
Vì sao /products/product_id không phải là Path Parameter?
-> lý do là vì thiếu dấu {}

Endpoint đúng cần sửa thành gì?
"/products/{product_id}"
"""