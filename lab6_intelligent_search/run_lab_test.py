from fastapi.testclient import TestClient
from lab6_intelligent_search.api.main import app

# Crear cliente de prueba
client = TestClient(app)

# --- 1️⃣ GET / ---
print("=== GET / ===")
response_root = client.get("/")
print(response_root.json())

# --- 2️⃣ POST /find-route con JSON solicitado ---
print("\n=== POST /find-route ===")
route_data = {"start": "A", "goal": "F"}
response_route = client.post("/find-route", json=route_data)
print(response_route.json())

# --- 3️⃣ GET /test-bayes ---
print("\n=== GET /test-bayes ===")
response_bayes = client.get("/test-bayes")
print(response_bayes.json())
