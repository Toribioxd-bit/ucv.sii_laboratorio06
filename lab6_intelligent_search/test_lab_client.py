from fastapi.testclient import TestClient
from lab6_intelligent_search.api.main import app

client = TestClient(app)

# --- GET raíz ---
print("=== GET / ===")
response_root = client.get("/")
print(response_root.json())

# --- POST /find-route ---
print("\n=== POST /find-route ===")
response_route = client.post("/find-route", json={"start": "A", "goal": "F"})
print(response_route.json())

# --- GET /test-bayes ---
print("\n=== GET /test-bayes ===")
response_bayes = client.get("/test-bayes")
print(response_bayes.json())