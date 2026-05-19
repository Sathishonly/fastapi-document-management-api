from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes.auth_routes import router as authroute
from app.routes.file_routes import router as fileroute
from app.middleware.loggingmiddleware import loggingmiddleware
import os

app = FastAPI()

app.include_router(authroute)
app.include_router(fileroute)

app.middleware("http")(loggingmiddleware) 


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_DIR = os.path.join(BASE_DIR, "Uploads")

app.mount("/uploads",StaticFiles(directory=UPLOAD_DIR),name="uploads")