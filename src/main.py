from fastapi import FastAPI
from routes import client_api, location_api
from routes.product_api import router as product_router
from routes.sale_api import router as sale_router
from routes.sale_detail_api import router as sale_detail_router
import models

app = FastAPI(
    title="Wholesale System",
    description="API Service",
    version="1.0.0"
)

# Endpoint de entrada o de raiz

@app.get("/")
def read_root():
    return { "Hello": "World" }

# Enpoints
app.include_router(client_api.router)
app.include_router(location_api.router)
app.include_router(product_router)
app.include_router(sale_router)
app.include_router(sale_detail_router)