from fastapi.testclient import TestClient
from main import app


def test_get_products():
    client = TestClient(app)
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Eraser", "price": 5},
        {"id": 2, "name": "Pencil", "price": 3},
	{"id": 3, "name": "Ruler", "price": 1},
	{"id": 4, "name": "Pen", "price": 7}]
def test_get_product():
    client=TestClient(app)
    response = client.get("/products/2")
    assert response.status_code == 200
    assert response.json() == {"id": 2, "name": "Pencil", "price": 3}
def test_get_missing_product():
    client = TestClient(app)
    response = client.get("products/5")
    assert response.status_code == 404
    assert response.json() == {"detail":"Product was not found"}
def test_valid_quote():
    body = {
        "items": [
            {"product_id": 2,"quantity": 3},
            {"product_id": 4,"quantity": 2}
        ]}
    client=TestClient(app)
    response = client.post("/orders/quote", json=body)
    assert response.status_code == 200
    assert response.json() == {"total": 23}

def test_unknown_product_quote():
    body = {
        "items": [
            {"product_id": 999,"quantity": 1},
        ]}
    client=TestClient(app)
    response = client.post("/orders/quote", json=body)
    assert response.status_code == 404
    assert response.json() == {"detail": "Product was not found"}
    
def test_Invalid_quantity_quote():
    body = {
        "items": [
            {"product_id": 1,"quantity": 0},
        ]}
    client=TestClient(app)
    response = client.post("/orders/quote", json=body)
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"
    