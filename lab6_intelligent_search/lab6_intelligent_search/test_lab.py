from fastapi.testclient import TestClient
from lab6_intelligent_search.api.main import app

client = TestClient(app)

# --- Probar POST /find-route ---
response_route = client.post("/find-route", json={"start": "A", "goal": "F"})
print("POST /find-route:", response_route.json())

# --- Probar GET /test-bayes ---
response_bayes = client.get("/test-bayes")
print("GET /test-bayes:", response_bayes.json())
