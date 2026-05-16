from fastapi import FastAPI
from lab6_intelligent_search.models.route_models import RouteRequest
from lab6_intelligent_search.services.search_service import find_route
from lab6_intelligent_search.bayesian.disease_network import inference

app = FastAPI()

# --- GET raíz ---
@app.get("/")
def root():
    return {"message": "API A* y Redes Bayesianas funcionando. Usa POST /find-route para calcular rutas"}

# --- POST /find-route ---
@app.post("/find-route")
def search_route(request: RouteRequest):
    return find_route(request.start, request.goal)

# --- GET /test-bayes ---
@app.get("/test-bayes")
def test_bayes():
    result = inference.query(variables=["Disease"], evidence={"Fever": 1})
    return {"Disease given Fever=1": result.values.tolist()}
