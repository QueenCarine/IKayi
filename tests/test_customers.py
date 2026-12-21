def test_create_customer(client):
    response = client.post("/customers", json={"name": "Mukamana", "phone": "0788000000"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Mukamana"
    assert data["id"] == 1


def test_create_customer_rejects_empty_name(client):
    response = client.post("/customers", json={"name": ""})
    assert response.status_code == 422